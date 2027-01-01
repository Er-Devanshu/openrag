
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import moderngl
import numpy as np
import pygame

# ============================================================
# CONFIGURATION
# ============================================================

LIVE_DIR = Path(__file__).resolve().parent
PROJECT_DIR = LIVE_DIR.parent
CONFIG_PATH = PROJECT_DIR / "config" / "live-architecture.json"

WIDTH = 1440
HEIGHT = 900
FPS = 60

BACKGROUND = (0.025, 0.027, 0.045)
VIOLET = (0.72, 0.63, 1.0)
MUTED = (0.55, 0.55, 0.65)

STATUS_COLORS = {
    "implemented": (0.30, 0.75, 0.60),
    "in_progress": (1.0, 0.59, 0.36),
    "planned": (0.58, 0.58, 0.67),
    "verified": (0.72, 0.63, 1.0),
}


def load_config() -> dict:
    if not CONFIG_PATH.is_file():
        raise FileNotFoundError(f"Configuration not found: {CONFIG_PATH}")

    with CONFIG_PATH.open("r", encoding="utf-8") as file:
        config = json.load(file)

    if not config.get("layers"):
        raise ValueError("Configuration has no architecture layers.")

    return config


# ============================================================
# MATRIX UTILITIES
# ============================================================

def normalize(v: np.ndarray) -> np.ndarray:
    length = np.linalg.norm(v)
    return v if length < 1e-8 else v / length


def perspective(fov, aspect, near, far):
    f = 1.0 / math.tan(math.radians(fov) / 2.0)
    m = np.zeros((4, 4), dtype="f4")
    m[0, 0] = f / aspect
    m[1, 1] = f
    m[2, 2] = (far + near) / (near - far)
    m[2, 3] = (2.0 * far * near) / (near - far)
    m[3, 2] = -1.0
    return m


def look_at(eye, target, up):
    forward = normalize(target - eye)
    right = normalize(np.cross(forward, up))
    actual_up = np.cross(right, forward)

    m = np.identity(4, dtype="f4")
    m[0, :3] = right
    m[1, :3] = actual_up
    m[2, :3] = -forward
    m[0, 3] = -np.dot(right, eye)
    m[1, 3] = -np.dot(actual_up, eye)
    m[2, 3] = np.dot(forward, eye)
    return m


def translation(x, y, z):
    m = np.identity(4, dtype="f4")
    m[:3, 3] = [x, y, z]
    return m


def scale(x, y, z):
    m = np.identity(4, dtype="f4")
    m[0, 0] = x
    m[1, 1] = y
    m[2, 2] = z
    return m


def matrix_bytes(m):
    return np.asarray(m, dtype="f4").T.tobytes()


# ============================================================
# SHADERS
# ============================================================

VERTEX_SHADER = """
#version 330

in vec3 in_position;
in vec3 in_normal;

uniform mat4 mvp;
uniform mat4 model;

out vec3 world_position;
out vec3 world_normal;

void main() {
    vec4 world = model * vec4(in_position, 1.0);
    world_position = world.xyz;
    world_normal = normalize(
        mat3(transpose(inverse(model))) * in_normal
    );
    gl_Position = mvp * vec4(in_position, 1.0);
}
"""


FRAGMENT_SHADER = """
#version 330

in vec3 world_position;
in vec3 world_normal;

uniform vec3 base_color;
uniform vec3 camera_position;
uniform float emissive;

out vec4 frag_color;

void main() {
    vec3 n = normalize(world_normal);
    vec3 v = normalize(camera_position - world_position);

    vec3 light_a = normalize(vec3(-5.0, 8.0, 7.0));
    vec3 light_b = normalize(vec3(5.0, 3.0, -6.0));

    float d1 = max(dot(n, light_a), 0.0);
    float d2 = max(dot(n, light_b), 0.0);

    vec3 h = normalize(light_a + v);
    float specular = pow(max(dot(n, h), 0.0), 48.0);
    float rim = pow(1.0 - max(dot(n, v), 0.0), 2.5);

    vec3 color = base_color * (0.24 + d1 * 0.56 + d2 * 0.20);
    color += vec3(0.72, 0.65, 1.0) * specular * 0.35;
    color += base_color * rim * 0.55;
    color += base_color * emissive;

    frag_color = vec4(color, 1.0);
}
"""


LINE_VERTEX_SHADER = """
#version 330

in vec3 in_position;
uniform mat4 mvp;

void main() {
    gl_Position = mvp * vec4(in_position, 1.0);
}
"""


LINE_FRAGMENT_SHADER = """
#version 330

uniform vec3 line_color;
out vec4 frag_color;

void main() {
    frag_color = vec4(line_color, 1.0);
}
"""


# Screen-space text shader.
TEXT_VERTEX_SHADER = """
#version 330

in vec2 in_position;
in vec2 in_uv;

out vec2 uv;

void main() {
    uv = in_uv;
    gl_Position = vec4(in_position, 0.0, 1.0);
}
"""


TEXT_FRAGMENT_SHADER = """
#version 330

in vec2 uv;

uniform sampler2D text_texture;
uniform vec3 text_color;

out vec4 frag_color;

void main() {
    float alpha = texture(text_texture, uv).r;
    frag_color = vec4(text_color, alpha);
}
"""


# ============================================================
# GEOMETRY
# ============================================================

def create_cube_vertices():
    faces = [
        ((0, 0, 1), [(-1, -1, 1), (1, -1, 1), (1, 1, 1), (-1, 1, 1)]),
        ((0, 0, -1), [(1, -1, -1), (-1, -1, -1), (-1, 1, -1), (1, 1, -1)]),
        ((1, 0, 0), [(1, -1, 1), (1, -1, -1), (1, 1, -1), (1, 1, 1)]),
        ((-1, 0, 0), [(-1, -1, -1), (-1, -1, 1), (-1, 1, 1), (-1, 1, -1)]),
        ((0, 1, 0), [(-1, 1, 1), (1, 1, 1), (1, 1, -1), (-1, 1, -1)]),
        ((0, -1, 0), [(-1, -1, -1), (1, -1, -1), (1, -1, 1), (-1, -1, 1)]),
    ]

    vertices = []
    for normal, corners in faces:
        a, b, c, d = corners
        for point in (a, b, c, a, c, d):
            vertices.extend([*point, *normal])

    return np.array(vertices, dtype="f4")


def create_outline_vertices():
    corners = [
        (-1, -1, -1), (1, -1, -1),
        (1, 1, -1), (-1, 1, -1),
        (-1, -1, 1), (1, -1, 1),
        (1, 1, 1), (-1, 1, 1),
    ]

    edges = [
        (0, 1), (1, 2), (2, 3), (3, 0),
        (4, 5), (5, 6), (6, 7), (7, 4),
        (0, 4), (1, 5), (2, 6), (3, 7),
    ]

    vertices = []
    for a, b in edges:
        vertices.extend(corners[a])
        vertices.extend(corners[b])

    return np.array(vertices, dtype="f4")


def create_grid_vertices(size=24, spacing=0.5):
    vertices = []

    for i in range(-size, size + 1):
        p = i * spacing
        extent = size * spacing

        vertices.extend([
            -extent, -4.65, p,
            extent, -4.65, p,
            p, -4.65, -extent,
            p, -4.65, extent,
        ])

    return np.array(vertices, dtype="f4")


# ============================================================
# RENDERER
# ============================================================

class OpenRAGRenderer:

    def __init__(self, config):
        self.config = config
        self.layers = config["layers"]

        pygame.init()

        pygame.display.gl_set_attribute(pygame.GL_CONTEXT_MAJOR_VERSION, 3)
        pygame.display.gl_set_attribute(pygame.GL_CONTEXT_MINOR_VERSION, 3)
        pygame.display.gl_set_attribute(
            pygame.GL_CONTEXT_PROFILE_MASK,
            pygame.GL_CONTEXT_PROFILE_CORE,
        )
        pygame.display.gl_set_attribute(pygame.GL_DEPTH_SIZE, 24)
        pygame.display.gl_set_attribute(pygame.GL_DOUBLEBUFFER, 1)

        self.screen = pygame.display.set_mode(
            (WIDTH, HEIGHT),
            pygame.OPENGL | pygame.DOUBLEBUF | pygame.RESIZABLE,
        )

        pygame.display.set_caption("OpenRAG | Interactive 3D Architecture")

        self.ctx = moderngl.create_context()
        self.ctx.enable(moderngl.DEPTH_TEST | moderngl.CULL_FACE)
        self.ctx.front_face = "ccw"
        self.ctx.cull_face = "back"

        self.cube_program = self.ctx.program(
            vertex_shader=VERTEX_SHADER,
            fragment_shader=FRAGMENT_SHADER,
        )

        self.line_program = self.ctx.program(
            vertex_shader=LINE_VERTEX_SHADER,
            fragment_shader=LINE_FRAGMENT_SHADER,
        )

        self.text_program = self.ctx.program(
            vertex_shader=TEXT_VERTEX_SHADER,
            fragment_shader=TEXT_FRAGMENT_SHADER,
        )
        self.text_program["text_texture"].value = 0

        self.cube_buffer = self.ctx.buffer(create_cube_vertices().tobytes())
        self.cube_vao = self.ctx.vertex_array(
            self.cube_program,
            [(self.cube_buffer, "3f 3f", "in_position", "in_normal")],
        )

        self.outline_buffer = self.ctx.buffer(
            create_outline_vertices().tobytes()
        )
        self.outline_vao = self.ctx.vertex_array(
            self.line_program,
            [(self.outline_buffer, "3f", "in_position")],
        )

        self.grid_buffer = self.ctx.buffer(create_grid_vertices().tobytes())
        self.grid_vao = self.ctx.vertex_array(
            self.line_program,
            [(self.grid_buffer, "3f", "in_position")],
        )

        # Reuse connection GPU resources across frames.
        self.connection_resources = []
        for _ in range(max(0, len(self.layers) - 1) * 3):
            buffer = self.ctx.buffer(reserve=6 * 4, dynamic=True)
            vao = self.ctx.vertex_array(
                self.line_program,
                [(buffer, "3f", "in_position")],
            )
            self.connection_resources.append((buffer, vao))

        self.camera_yaw = math.radians(-28)
        self.camera_pitch = math.radians(25)
        self.camera_distance = 15.5

        self.explode = 0.0
        self.target_explode = 0.0
        self.auto_rotate = False

        self.isolated_layer = None
        self.selected_component = None

        self.dragging = False
        self.mouse_moved = False
        self.last_mouse = (0, 0)

        self.width = WIDTH
        self.height = HEIGHT

        self.font = pygame.font.SysFont("Menlo", 15)
        self.small_font = pygame.font.SysFont("Menlo", 12)
        self.heading_font = pygame.font.SysFont("Menlo", 19, bold=True)
        self.title_font = pygame.font.SysFont("Menlo", 24, bold=True)

        self.text_cache = {}
        self.text_buffer = self.ctx.buffer(reserve=6 * 4 * 4, dynamic=True)
        self.text_vao = self.ctx.vertex_array(
            self.text_program,
            [(self.text_buffer, "2f 2f", "in_position", "in_uv")],
        )

        self.running = True
        self.clock = pygame.time.Clock()

    # --------------------------------------------------------
    # Camera
    # --------------------------------------------------------

    def get_camera(self):
        horizontal = math.cos(self.camera_pitch)

        eye = np.array([
            self.camera_distance * horizontal * math.sin(self.camera_yaw),
            self.camera_distance * math.sin(self.camera_pitch),
            self.camera_distance * horizontal * math.cos(self.camera_yaw),
        ], dtype="f4")

        view = look_at(
            eye,
            np.array([0.0, 0.0, 0.0], dtype="f4"),
            np.array([0.0, 1.0, 0.0], dtype="f4"),
        )

        return eye, view

    def get_projection(self):
        return perspective(
            43.0,
            self.width / max(1, self.height),
            0.1,
            100.0,
        )

    def get_mvp(self, model, view):
        return self.get_projection() @ view @ model

    def project(self, point, view):
        world = np.array([*point, 1.0], dtype="f4")
        clip = self.get_projection() @ view @ world

        if clip[3] <= 0:
            return None

        ndc = clip[:3] / clip[3]

        if abs(ndc[0]) > 1.2 or abs(ndc[1]) > 1.2:
            return None

        x = int((ndc[0] + 1.0) * 0.5 * self.width)
        y = int((1.0 - ndc[1]) * 0.5 * self.height)

        return x, y

    # --------------------------------------------------------
    # 3D drawing
    # --------------------------------------------------------

    def draw_cube(self, model, view, color, emissive=0.0):
        self.cube_program["mvp"].write(
            matrix_bytes(self.get_mvp(model, view))
        )
        self.cube_program["model"].write(matrix_bytes(model))
        self.cube_program["base_color"].value = color
        self.cube_program["camera_position"].value = tuple(
            float(v) for v in self.get_camera()[0]
        )
        self.cube_program["emissive"].value = emissive

        self.cube_vao.render(moderngl.TRIANGLES)

    def draw_outline(self, model, view, color):
        self.line_program["mvp"].write(
            matrix_bytes(self.get_mvp(model, view))
        )
        self.line_program["line_color"].value = color
        self.outline_vao.render(moderngl.LINES)

    def draw_grid(self, view):
        model = np.identity(4, dtype="f4")

        self.line_program["mvp"].write(
            matrix_bytes(self.get_mvp(model, view))
        )
        self.line_program["line_color"].value = (0.22, 0.20, 0.34)
        self.grid_vao.render(moderngl.LINES)

    def draw_spine(self, view, elapsed):
        self.draw_cube(
            translation(0, 0, 0) @ scale(0.035, 3.6, 0.035),
            view,
            (0.43, 0.32, 0.85),
            0.45,
        )

        for i in range(9):
            phase = (elapsed * 0.48 + i / 9.0) % 1.0
            y = -3.5 + phase * 7.0
            pulse = 0.055 + 0.018 * math.sin(elapsed * 5.0 + i)

            self.draw_cube(
                translation(0, y, 0) @ scale(pulse, pulse, pulse),
                view,
                (0.75, 0.63, 1.0),
                1.2,
            )

    def get_component_position(self, layer_index, component_index):
        total = len(self.layers)
        layer = self.layers[layer_index]

        offset = (layer_index - (total - 1) / 2.0) * 1.55
        z = float(layer["z"]) + offset * self.explode

        count = len(layer["components"])
        x = (component_index - (count - 1) / 2.0) * 2.05

        return x, 0.35, z + 0.04

    def draw_architecture(self, view, elapsed):
        total = len(self.layers)

        for layer_index, layer in enumerate(self.layers):
            base_z = float(layer["z"])
            offset = (layer_index - (total - 1) / 2.0) * 1.55
            z = base_z + offset * self.explode

            base_color = tuple(float(v) for v in layer["color"])

            active = (
                self.isolated_layer is None
                or self.isolated_layer == layer_index
            )

            dim = 1.0 if active else 0.17
            color = tuple(v * dim for v in base_color)

            plate = translation(0, 0, z) @ scale(3.55, 0.11, 1.45)

            self.draw_cube(plate, view, color, 0.08 if active else 0.0)

            self.draw_outline(
                plate @ scale(1.015, 1.2, 1.025),
                view,
                tuple(v * dim for v in base_color),
            )

            strip = (
                translation(0, -0.08, z + 1.43)
                @ scale(3.15, 0.018, 0.018)
            )
            self.draw_cube(
                strip,
                view,
                base_color,
                0.85 if active else 0.0,
            )

            for component_index, component in enumerate(layer["components"]):
                name = (
                    component["name"]
                    if isinstance(component, dict)
                    else str(component)
                )

                x, _, component_z = self.get_component_position(
                    layer_index,
                    component_index,
                )

                selected = (
                    self.selected_component
                    == (layer_index, component_index)
                )

                height = 0.32 + 0.035 * math.sin(
                    elapsed * 1.2 + layer_index + component_index
                )

                component_model = (
                    translation(x, 0.35, component_z)
                    @ scale(0.72, height, 0.48)
                )

                component_color = tuple(
                    min(1.0, v * 1.14) for v in base_color
                )

                if not active:
                    component_color = tuple(v * 0.17 for v in component_color)

                if selected:
                    component_color = (0.85, 0.72, 1.0)

                self.draw_cube(
                    component_model,
                    view,
                    component_color,
                    0.38 if selected else 0.13 if active else 0.0,
                )

                self.draw_outline(
                    component_model @ scale(1.025, 1.08, 1.025),
                    view,
                    (0.90, 0.78, 1.0) if selected else (
                        0.78 * dim, 0.70 * dim, 1.0 * dim
                    ),
                )

                marker = (
                    translation(
                        x,
                        0.35 + height + 0.025,
                        component_z,
                    )
                    @ scale(0.12, 0.025, 0.12)
                )

                self.draw_cube(
                    marker,
                    view,
                    (0.83, 0.73, 1.0),
                    1.0 if selected else 0.45,
                )

                screen_position = self.project(
                    (x, 0.95 + height, component_z),
                    view,
                )

                if screen_position and active:
                    self.draw_text(
                        name,
                        screen_position[0],
                        screen_position[1],
                        (220, 210, 255) if selected else (170, 165, 195),
                        self.small_font,
                    )

    # --------------------------------------------------------
    # Component connections
    # --------------------------------------------------------

    def draw_connections(self, view, elapsed):
        """
        Draw animated vertical links between component layers.
        These lines are a visual representation of architectural
        relationships, not a claim of implemented runtime traffic.
        """
        if self.isolated_layer is not None:
            return

        for layer_index in range(len(self.layers) - 1):
            upper = self.layers[layer_index]
            lower = self.layers[layer_index + 1]

            upper_z = float(upper["z"])
            lower_z = float(lower["z"])

            upper_offset = (
                layer_index - (len(self.layers) - 1) / 2.0
            ) * 1.55
            lower_offset = (
                layer_index + 1 - (len(self.layers) - 1) / 2.0
            ) * 1.55

            upper_z += upper_offset * self.explode
            lower_z += lower_offset * self.explode

            for component_index in range(3):
                x = (component_index - 1) * 2.05

                start = np.array([x, 0.0, upper_z], dtype="f4")
                end = np.array([x, 0.0, lower_z], dtype="f4")

                vertices = np.array(
                    [start, end],
                    dtype="f4",
                )

                resource_index = layer_index * 3 + component_index
                buffer, vao = self.connection_resources[resource_index]
                buffer.write(vertices.tobytes())

                model = np.identity(4, dtype="f4")
                self.line_program["mvp"].write(
                    matrix_bytes(self.get_mvp(model, view))
                )
                self.line_program["line_color"].value = (
                    0.35, 0.29, 0.60
                )

                vao.render(moderngl.LINES)

                # Moving light marker along the connection.
                phase = (elapsed * 0.45 + component_index * 0.23) % 1.0
                y = 0.0
                z = upper_z + (lower_z - upper_z) * phase

                self.draw_cube(
                    translation(x, y, z) @ scale(0.035, 0.035, 0.035),
                    view,
                    (0.78, 0.67, 1.0),
                    1.25,
                )

    # --------------------------------------------------------
    # Screen-space text and information panel
    # --------------------------------------------------------

    def draw_text(self, value, x, y, color=(215, 208, 242), font=None):
        if font is None:
            font = self.font

        key = (value, color, font.get_height())

        if key not in self.text_cache:
            surface = font.render(value, True, color)
            raw = pygame.image.tobytes(surface, "RGBA", True)

            texture = self.ctx.texture(
                surface.get_size(),
                4,
                raw,
            )
            texture.filter = (moderngl.LINEAR, moderngl.LINEAR)

            self.text_cache[key] = (
                texture,
                surface.get_width(),
                surface.get_height(),
            )

        texture, text_width, text_height = self.text_cache[key]

        x1 = (x / self.width) * 2.0 - 1.0
        x2 = ((x + text_width) / self.width) * 2.0 - 1.0

        y1 = 1.0 - (y / self.height) * 2.0
        y2 = 1.0 - ((y + text_height) / self.height) * 2.0

        vertices = np.array([
            x1, y2, 0, 1,
            x2, y2, 1, 1,
            x2, y1, 1, 0,

            x1, y2, 0, 1,
            x2, y1, 1, 0,
            x1, y1, 0, 0,
        ], dtype="f4")

        self.text_buffer.write(vertices.tobytes())

        texture.use(location=0)
        self.text_program["text_color"].value = (1.0, 1.0, 1.0)

        self.text_vao.render(moderngl.TRIANGLES, vertices=6)

    def draw_hud(self):
        self.ctx.disable(moderngl.DEPTH_TEST)
        self.ctx.enable(moderngl.BLEND)
        self.ctx.blend_func = (
            moderngl.SRC_ALPHA,
            moderngl.ONE_MINUS_SRC_ALPHA,
        )

        self.draw_text(
            "OPENRAG  /  MASTER ARCHITECTURE",
            35,
            28,
            (224, 216, 255),
            self.title_font,
        )

        self.draw_text(
            "INTERACTIVE SYSTEM EXPLORER",
            37,
            62,
            (145, 137, 175),
            self.small_font,
        )

        self.draw_text(
            "SPACE  EXPLODE",
            37,
            self.height - 74,
            (180, 170, 215),
            self.small_font,
        )
        self.draw_text(
            "1-7  ISOLATE LAYER",
            37,
            self.height - 53,
            (180, 170, 215),
            self.small_font,
        )
        self.draw_text(
            "0  SHOW ALL     A  AUTO ROTATE     R  RESET",
            37,
            self.height - 32,
            (180, 170, 215),
            self.small_font,
        )

        if self.isolated_layer is not None:
            layer_name = self.layers[self.isolated_layer]["name"]
            self.draw_text(
                f"ISOLATED: {layer_name}",
                self.width - 330,
                35,
                (195, 174, 255),
                self.heading_font,
            )
        else:
            self.draw_text(
                "ALL LAYERS",
                self.width - 180,
                35,
                (160, 155, 180),
                self.small_font,
            )

        self.draw_info_panel()

        self.ctx.disable(moderngl.BLEND)
        self.ctx.enable(moderngl.DEPTH_TEST)

    def draw_info_panel(self):
        if self.selected_component is None:
            self.draw_text(
                "SELECT A COMPONENT",
                self.width - 330,
                self.height - 155,
                (205, 195, 240),
                self.heading_font,
            )
            self.draw_text(
                "Click a 3D component to inspect it.",
                self.width - 330,
                self.height - 125,
                (145, 140, 165),
                self.small_font,
            )
            return

        layer_index, component_index = self.selected_component
        layer = self.layers[layer_index]
        component = layer["components"][component_index]

        if isinstance(component, dict):
            name = component.get("name", "Unnamed component")
            description = component.get("description", "No description available.")
            status = component.get("status", "planned")
        else:
            name = str(component)
            description = "No component description available."
            status = "planned"

        panel_x = self.width - 370
        panel_y = self.height - 225

        self.draw_text(
            "COMPONENT INSPECTOR",
            panel_x,
            panel_y,
            (185, 170, 225),
            self.small_font,
        )

        self.draw_text(
            name,
            panel_x,
            panel_y + 29,
            (230, 220, 255),
            self.heading_font,
        )

        self.draw_text(
            f"LAYER: {layer['name']}",
            panel_x,
            panel_y + 64,
            (170, 160, 195),
            self.small_font,
        )

        status_color = STATUS_COLORS.get(status, MUTED)
        status_label = status.replace("_", " ").upper()

        self.draw_text(
            f"STATUS: {status_label}",
            panel_x,
            panel_y + 89,
            tuple(int(v * 255) for v in status_color),
            self.small_font,
        )

        # Wrap descriptions to fit the inspector area.
        words = description.split()
        lines = []
        current = ""

        for word in words:
            candidate = f"{current} {word}".strip()
            if len(candidate) > 43:
                lines.append(current)
                current = word
            else:
                current = candidate

        if current:
            lines.append(current)

        for index, line in enumerate(lines[:3]):
            self.draw_text(
                line,
                panel_x,
                panel_y + 117 + index * 19,
                (170, 165, 190),
                self.small_font,
            )

    # --------------------------------------------------------
    # Selection and interaction
    # --------------------------------------------------------

    def select_component_at(self, mouse_position):
        _, view = self.get_camera()

        mouse_x, mouse_y = mouse_position
        best_distance = 34.0
        best_match = None

        for layer_index, layer in enumerate(self.layers):
            if (
                self.isolated_layer is not None
                and layer_index != self.isolated_layer
            ):
                continue

            for component_index, _ in enumerate(layer["components"]):
                x, y, z = self.get_component_position(
                    layer_index,
                    component_index,
                )

                screen = self.project((x, y, z), view)

                if screen is None:
                    continue

                distance = math.dist(
                    (mouse_x, mouse_y),
                    screen,
                )

                if distance < best_distance:
                    best_distance = distance
                    best_match = (layer_index, component_index)

        self.selected_component = best_match

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            elif event.type == pygame.VIDEORESIZE:
                self.width = max(1, event.w)
                self.height = max(1, event.h)
                self.ctx.viewport = (
                    0, 0, self.width, self.height
                )

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False

                elif event.key == pygame.K_SPACE:
                    self.target_explode = (
                        0.0 if self.target_explode > 0.5 else 1.0
                    )

                elif event.key == pygame.K_r:
                    self.camera_yaw = math.radians(-28)
                    self.camera_pitch = math.radians(25)
                    self.camera_distance = 15.5

                elif event.key == pygame.K_a:
                    self.auto_rotate = not self.auto_rotate

                elif event.key == pygame.K_0:
                    self.isolated_layer = None

                elif pygame.K_1 <= event.key <= pygame.K_7:
                    index = event.key - pygame.K_1
                    if index < len(self.layers):
                        self.isolated_layer = index
                        self.selected_component = None

            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    self.dragging = True
                    self.mouse_moved = False
                    self.last_mouse = event.pos

                elif event.button == 4:
                    self.camera_distance = max(
                        8.0, self.camera_distance - 0.8
                    )

                elif event.button == 5:
                    self.camera_distance = min(
                        28.0, self.camera_distance + 0.8
                    )

            elif event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1:
                    if not self.mouse_moved:
                        self.select_component_at(event.pos)
                    self.dragging = False

            elif event.type == pygame.MOUSEMOTION and self.dragging:
                mouse_x, mouse_y = event.pos
                previous_x, previous_y = self.last_mouse

                dx = mouse_x - previous_x
                dy = mouse_y - previous_y

                if abs(dx) + abs(dy) > 2:
                    self.mouse_moved = True

                self.camera_yaw += dx * 0.006
                self.camera_pitch += dy * 0.006

                self.camera_pitch = max(
                    math.radians(-10),
                    min(math.radians(75), self.camera_pitch),
                )

                self.last_mouse = event.pos

            elif event.type == pygame.MOUSEWHEEL:
                self.camera_distance = max(
                    8.0,
                    min(28.0, self.camera_distance - event.y * 0.7),
                )

    # --------------------------------------------------------
    # Main rendering loop
    # --------------------------------------------------------

    def render(self):
        elapsed = pygame.time.get_ticks() / 1000.0

        if self.auto_rotate and not self.dragging:
            self.camera_yaw += 0.0018

        self.explode += (
            self.target_explode - self.explode
        ) * 0.075

        _, view = self.get_camera()

        self.ctx.viewport = (0, 0, self.width, self.height)
        self.ctx.clear(*BACKGROUND, 1.0, depth=1.0)

        self.ctx.enable(moderngl.DEPTH_TEST)
        self.ctx.disable(moderngl.BLEND)

        self.draw_grid(view)
        self.draw_connections(view, elapsed)
        self.draw_spine(view, elapsed)
        self.draw_architecture(view, elapsed)

        self.draw_hud()

        self.ctx.finish()
        pygame.display.flip()

    def run(self):
        print("\nOPENRAG | INTERACTIVE 3D ARCHITECTURE")
        print("---------------------------------------")
        print("Mouse click : Inspect component")
        print("Mouse drag  : Rotate")
        print("Mouse wheel : Zoom")
        print("SPACE       : Explode / assemble")
        print("1-6         : Isolate architecture layer")
        print("0           : Show all layers")
        print("A           : Toggle auto rotation")
        print("R           : Reset camera")
        print("ESC         : Exit")
        print("---------------------------------------\n")

        try:
            while self.running:
                self.handle_events()
                self.render()
                self.clock.tick(FPS)
        finally:
            self.shutdown()

    def shutdown(self):
        for texture, _, _ in self.text_cache.values():
            texture.release()

        resources = [
            self.cube_vao,
            self.cube_buffer,
            self.outline_vao,
            self.outline_buffer,
            self.grid_vao,
            self.grid_buffer,
            self.text_vao,
            self.text_buffer,
            self.cube_program,
            self.line_program,
            self.text_program,
        ]

        for buffer, vao in self.connection_resources:
            vao.release()
            buffer.release()

        for resource in resources:
            resource.release()

        pygame.quit()


# ============================================================
# ENTRY POINT
# ============================================================

def main():
    try:
        config = load_config()
        print(f"Loaded architecture: {CONFIG_PATH}")

        renderer = OpenRAGRenderer(config)
        renderer.run()
        return 0

    except KeyboardInterrupt:
        return 0

    except Exception as error:
        print(f"\nRenderer error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())

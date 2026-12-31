from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import moderngl
import numpy as np
import pygame

LIVE_DIR = Path(__file__).resolve().parent
PROJECT_DIR = LIVE_DIR.parent
CONFIG_PATH = PROJECT_DIR / "config" / "live-architecture.json"
WIDTH, HEIGHT, FPS = 1440, 900, 60
BACKGROUND = (0.025, 0.027, 0.045)
MUTED = (0.55, 0.55, 0.65)
STATUS_COLORS = {
    "implemented": (0.30, 0.75, 0.60), "in_progress": (1.0, 0.59, 0.36),
    "planned": (0.58, 0.58, 0.67), "verified": (0.72, 0.63, 1.0),
}


def load_config() -> dict:
    if not CONFIG_PATH.is_file():
        raise FileNotFoundError(f"Configuration not found: {CONFIG_PATH}")
    with CONFIG_PATH.open("r", encoding="utf-8") as f:
        config = json.load(f)
    if not config.get("layers"):
        raise ValueError("Configuration has no architecture layers.")
    return config


def normalize(v):
    length = np.linalg.norm(v)
    return v if length < 1e-8 else v / length


def perspective(fov, aspect, near, far):
    f = 1.0 / math.tan(math.radians(fov) / 2.0)
    m = np.zeros((4, 4), dtype="f4")
    m[0, 0], m[1, 1] = f / aspect, f
    m[2, 2] = (far + near) / (near - far)
    m[2, 3] = (2.0 * far * near) / (near - far)
    m[3, 2] = -1.0
    return m


def look_at(eye, target, up):
    forward = normalize(target - eye)
    right = normalize(np.cross(forward, up))
    actual_up = np.cross(right, forward)
    m = np.identity(4, dtype="f4")
    m[0, :3], m[1, :3], m[2, :3] = right, actual_up, -forward
    m[0, 3], m[1, 3], m[2, 3] = -np.dot(right, eye), -np.dot(actual_up, eye), np.dot(forward, eye)
    return m


def translation(x, y, z):
    m = np.identity(4, dtype="f4")
    m[:3, 3] = [x, y, z]
    return m


def scale(x, y, z):
    m = np.identity(4, dtype="f4")
    m[0, 0], m[1, 1], m[2, 2] = x, y, z
    return m


def matrix_bytes(m):
    return np.asarray(m, dtype="f4").T.tobytes()


def create_bevelled_box(bevel=0.13, segments=4):
    """Generate a bevelled unit box; bevel bands have smoothly interpolated normals."""
    vertices, inner = [], 1.0 - bevel
    # Each face is sampled on a grid, then projected onto a rounded-box surface.
    for axis, sign in ((0, 1), (0, -1), (1, 1), (1, -1), (2, 1), (2, -1)):
        other = [i for i in range(3) if i != axis]
        points = []
        for j in range(segments + 1):
            for i in range(segments + 1):
                q = np.zeros(3, dtype="f4")
                q[axis] = sign
                q[other[0]] = -1.0 + 2.0 * i / segments
                q[other[1]] = -1.0 + 2.0 * j / segments
                core = np.clip(q, -inner, inner)
                delta = q - core
                n = normalize(delta) if np.linalg.norm(delta) > 1e-7 else np.eye(3, dtype="f4")[axis] * sign
                p = core + n * bevel
                points.append((p, n))
        for j in range(segments):
            for i in range(segments):
                a = j * (segments + 1) + i
                for idx in (a, a + 1, a + segments + 2, a, a + segments + 2, a + segments + 1):
                    p, n = points[idx]
                    vertices.extend((*p, *n))
    return np.asarray(vertices, dtype="f4")


def create_cube_outline():
    corners = [(-1,-1,-1),(1,-1,-1),(1,1,-1),(-1,1,-1),(-1,-1,1),(1,-1,1),(1,1,1),(-1,1,1)]
    edges = [(0,1),(1,2),(2,3),(3,0),(4,5),(5,6),(6,7),(7,4),(0,4),(1,5),(2,6),(3,7)]
    return np.asarray([v for a,b in edges for v in (*corners[a], *corners[b])], dtype="f4")


def create_grid_vertices(size=24, spacing=0.5):
    out, extent = [], size * spacing
    for i in range(-size, size + 1):
        p = i * spacing
        out.extend((-extent,-4.65,p, extent,-4.65,p, p,-4.65,-extent, p,-4.65,extent))
    return np.asarray(out, dtype="f4")


VERTEX_SHADER = """#version 330
in vec3 in_position; in vec3 in_normal;
uniform mat4 mvp; uniform mat4 model;
out vec3 world_position; out vec3 world_normal;
void main(){ vec4 w=model*vec4(in_position,1.0); world_position=w.xyz;
world_normal=normalize(mat3(transpose(inverse(model)))*in_normal); gl_Position=mvp*vec4(in_position,1.0); }
"""
FRAGMENT_SHADER = """#version 330
in vec3 world_position; in vec3 world_normal;
uniform vec3 base_color; uniform vec3 camera_position;
uniform float emissive; uniform float metallic; uniform float roughness; uniform float opacity;
out vec4 frag_color;
void main(){ vec3 n=normalize(world_normal); vec3 v=normalize(camera_position-world_position);
vec3 l1=normalize(vec3(-5.0,8.0,7.0)); vec3 l2=normalize(vec3(5.0,3.0,-6.0));
float d1=max(dot(n,l1),0.0); float d2=max(dot(n,l2),0.0); vec3 h=normalize(l1+v);
float sp=pow(max(dot(n,h),0.0),mix(10.0,96.0,1.0-roughness));
float rim=pow(1.0-max(dot(n,v),0.0),2.4); vec3 tint=mix(vec3(0.82,0.79,1.0),base_color,metallic);
vec3 c=base_color*(0.19+d1*0.52+d2*0.18)+tint*sp*(0.18+metallic*0.42)+base_color*rim*0.34+base_color*emissive;
frag_color=vec4(c,opacity); }
"""
LINE_VERTEX_SHADER = """#version 330
in vec3 in_position; uniform mat4 mvp; void main(){gl_Position=mvp*vec4(in_position,1.0);}
"""
LINE_FRAGMENT_SHADER = """#version 330
uniform vec3 line_color; uniform float line_alpha; out vec4 frag_color;
void main(){frag_color=vec4(line_color,line_alpha);}
"""
TEXT_VERTEX_SHADER = """#version 330
in vec2 in_position; in vec2 in_uv; out vec2 uv;
void main(){uv=in_uv;gl_Position=vec4(in_position,0.0,1.0);}
"""
TEXT_FRAGMENT_SHADER = """#version 330
in vec2 uv; uniform sampler2D text_texture; uniform vec3 text_color; out vec4 frag_color;
void main(){float a=texture(text_texture,uv).r;frag_color=vec4(text_color,a);}
"""


class OpenRAGRenderer:
    def __init__(self, config):
        self.config, self.layers = config, config["layers"]
        pygame.init()
        pygame.display.gl_set_attribute(pygame.GL_CONTEXT_MAJOR_VERSION, 3)
        pygame.display.gl_set_attribute(pygame.GL_CONTEXT_MINOR_VERSION, 3)
        pygame.display.gl_set_attribute(pygame.GL_CONTEXT_PROFILE_MASK, pygame.GL_CONTEXT_PROFILE_CORE)
        pygame.display.gl_set_attribute(pygame.GL_DEPTH_SIZE, 24)
        pygame.display.gl_set_attribute(pygame.GL_DOUBLEBUFFER, 1)
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.OPENGL | pygame.DOUBLEBUF | pygame.RESIZABLE)
        pygame.display.set_caption("OpenRAG | Interactive 3D Architecture")
        self.ctx = moderngl.create_context()
        self.ctx.enable(moderngl.DEPTH_TEST)
        self.ctx.disable(moderngl.CULL_FACE)
        self.box_program = self.ctx.program(vertex_shader=VERTEX_SHADER, fragment_shader=FRAGMENT_SHADER)
        self.line_program = self.ctx.program(vertex_shader=LINE_VERTEX_SHADER, fragment_shader=LINE_FRAGMENT_SHADER)
        self.text_program = self.ctx.program(vertex_shader=TEXT_VERTEX_SHADER, fragment_shader=TEXT_FRAGMENT_SHADER)
        self.text_program["text_texture"].value = 0
        self.box_buffer = self.ctx.buffer(create_bevelled_box().tobytes())
        self.box_vao = self.ctx.vertex_array(self.box_program, [(self.box_buffer,"3f 3f","in_position","in_normal")])
        self.outline_buffer = self.ctx.buffer(create_cube_outline().tobytes())
        self.outline_vao = self.ctx.vertex_array(self.line_program, [(self.outline_buffer,"3f","in_position")])
        self.grid_buffer = self.ctx.buffer(create_grid_vertices().tobytes())
        self.grid_vao = self.ctx.vertex_array(self.line_program, [(self.grid_buffer,"3f","in_position")])
        # Reuse connection GPU resources instead of allocating buffers every frame.
        self.connection_resources = []
        for _ in range(3):
            buffer = self.ctx.buffer(reserve=6 * 4)
            vao = self.ctx.vertex_array(self.line_program, [(buffer, "3f", "in_position")])
            self.connection_resources.append((buffer, vao))
        self.camera_yaw, self.camera_pitch, self.camera_distance = math.radians(-28), math.radians(25), 15.5
        self.explode = self.target_explode = 0.0
        self.auto_rotate = False
        self.isolated_layer = self.selected_component = None
        self.dragging = self.mouse_moved = False
        self.last_mouse = (0, 0)
        self.width, self.height = WIDTH, HEIGHT
        self.font = pygame.font.SysFont("Menlo",15)
        self.small_font = pygame.font.SysFont("Menlo",12)
        self.heading_font = pygame.font.SysFont("Menlo",19,bold=True)
        self.title_font = pygame.font.SysFont("Menlo",24,bold=True)
        self.text_cache = {}
        self.running, self.clock = True, pygame.time.Clock()

    def get_camera(self):
        h = math.cos(self.camera_pitch)
        eye = np.array([self.camera_distance*h*math.sin(self.camera_yaw), self.camera_distance*math.sin(self.camera_pitch), self.camera_distance*h*math.cos(self.camera_yaw)],dtype="f4")
        view = look_at(eye,np.array([0.,0.,0.],dtype="f4"),np.array([0.,1.,0.],dtype="f4"))
        return eye,view

    def projection(self): return perspective(43.,self.width/max(1,self.height),.1,100.)
    def mvp(self,model,view): return self.projection()@view@model

    def project(self,point,view):
        clip=self.projection()@view@np.array([*point,1.],dtype="f4")
        if clip[3]<=0:return None
        ndc=clip[:3]/clip[3]
        if abs(ndc[0])>1.2 or abs(ndc[1])>1.2:return None
        return int((ndc[0]+1)*.5*self.width),int((1-ndc[1])*.5*self.height)

    def draw_box(self,model,view,color,emissive=0.,metallic=.35,roughness=.38,opacity=1.):
        eye,_=self.get_camera()
        self.box_program["mvp"].write(matrix_bytes(self.mvp(model,view)))
        self.box_program["model"].write(matrix_bytes(model))
        self.box_program["base_color"].value=color
        self.box_program["camera_position"].value=tuple(float(v) for v in eye)
        self.box_program["emissive"].value=emissive
        self.box_program["metallic"].value=metallic
        self.box_program["roughness"].value=roughness
        self.box_program["opacity"].value=opacity
        self.box_vao.render(moderngl.TRIANGLES)

    def draw_outline(self,model,view,color,alpha=.72):
        self.line_program["mvp"].write(matrix_bytes(self.mvp(model,view)))
        self.line_program["line_color"].value=color
        self.line_program["line_alpha"].value=alpha
        self.outline_vao.render(moderngl.LINES)

    def draw_grid(self,view):
        self.line_program["mvp"].write(matrix_bytes(self.mvp(np.identity(4,dtype="f4"),view)))
        self.line_program["line_color"].value=(.16,.15,.24)
        self.line_program["line_alpha"].value=.42
        self.grid_vao.render(moderngl.LINES)

    def layer_z(self,index):
        offset=(index-(len(self.layers)-1)/2.)*1.55
        return float(self.layers[index]["z"])+offset*self.explode

    def component_position(self,li,ci):
        count=len(self.layers[li]["components"])
        return (ci-(count-1)/2.)*2.05,.35,self.layer_z(li)+.04

    def draw_spine(self,view,elapsed):
        self.draw_box(translation(0,0,0)@scale(.035,3.6,.035),view,(.38,.27,.78),.48,.8,.2)
        for i in range(9):
            phase=(elapsed*.48+i/9.)%1.; y=-3.5+phase*7.
            pulse=.055+.018*math.sin(elapsed*5.+i)
            self.draw_box(translation(0,y,0)@scale(pulse,pulse,pulse),view,(.78,.67,1.),1.,.2,.15)

    def draw_architecture(self,view,elapsed):
        for li,layer in enumerate(self.layers):
            z=self.layer_z(li); base=tuple(float(v) for v in layer["color"])
            active=self.isolated_layer is None or self.isolated_layer==li
            dim=1. if active else .16
            plate=translation(0,0,z)@scale(3.55,.105,1.45)
            self.draw_box(plate,view,tuple(v*.76*dim for v in base),.035 if active else 0.,.72,.24,.90)
            self.draw_outline(plate@scale(1.01,1.08,1.015),view,tuple(v*dim for v in base),.55 if active else .12)
            rail=translation(0,-.10,z+1.40)@scale(3.12,.018,.018)
            self.draw_box(rail,view,base,.75 if active else 0.,.5,.22)
            for ci,component in enumerate(layer["components"]):
                name=component.get("name","Component") if isinstance(component,dict) else str(component)
                x,_,cz=self.component_position(li,ci)
                selected=self.selected_component==(li,ci)
                height=.32+.018*math.sin(elapsed*1.25+li+ci)
                model=translation(x,.35,cz)@scale(.72,height,.48)
                color=(.88,.75,1.) if selected else tuple(min(1.,v*1.10)*dim for v in base)
                self.draw_box(model,view,color,.42 if selected else (.13 if active else 0.),.62,.26)
                edge=(.95,.84,1.) if selected else tuple(v*dim for v in (.62,.55,.82))
                self.draw_outline(model@scale(1.025,1.07,1.025),view,edge,.95 if selected else (.40 if active else .10))
                cap=translation(x,.35+height+.025,cz)@scale(.12,.025,.12)
                self.draw_box(cap,view,(.83,.73,1.),.75 if selected else .38,.55,.2)
                screen=self.project((x,.95+height,cz),view)
                if screen and active:self.draw_text(name,screen[0],screen[1],(230,218,255) if selected else (165,160,190),self.small_font)

    def draw_connections(self,view,elapsed):
        if self.isolated_layer is not None:return
        for li in range(len(self.layers)-1):
            upper,lower=self.layer_z(li),self.layer_z(li+1)
            for ci in range(3):
                x=(ci-1)*2.05
                verts=np.asarray([(x,0.,upper),(x,0.,lower)],dtype="f4")
                buf,vao=self.connection_resources[ci]
                buf.write(verts.tobytes())
                self.line_program["mvp"].write(matrix_bytes(self.mvp(np.identity(4,dtype="f4"),view)))
                self.line_program["line_color"].value=(.40,.32,.66)
                self.line_program["line_alpha"].value=.42
                vao.render(moderngl.LINES)
                phase=(elapsed*.45+ci*.23)%1.
                z=upper+(lower-upper)*phase
                self.draw_box(translation(x,0,z)@scale(.035,.035,.035),view,(.78,.67,1.),1.15,.2,.16)

    def draw_text(self,value,x,y,color=(215,208,242),font=None):
        font=font or self.font; key=(value,color,font.get_height())
        if key not in self.text_cache:
            surface=font.render(value,True,color)
            raw=pygame.image.tobytes(surface,"RGBA",True)
            texture=self.ctx.texture(surface.get_size(),4,raw)
            texture.filter=(moderngl.LINEAR,moderngl.LINEAR)
            self.text_cache[key]=(texture,surface.get_width(),surface.get_height())
        texture,tw,th=self.text_cache[key]
        x1,x2=(x/self.width)*2-1,((x+tw)/self.width)*2-1
        y1,y2=1-(y/self.height)*2,1-((y+th)/self.height)*2
        verts=np.asarray([x1,y2,0,1,x2,y2,1,1,x2,y1,1,0,x1,y2,0,1,x2,y1,1,0,x1,y1,0,0],dtype="f4")
        buf=self.ctx.buffer(verts.tobytes())
        vao=self.ctx.vertex_array(self.text_program,[(buf,"2f 2f","in_position","in_uv")])
        texture.use(0); self.text_program["text_color"].value=(1.,1.,1.)
        vao.render(moderngl.TRIANGLES); vao.release(); buf.release()

    def draw_info_panel(self):
        px,py=self.width-370,self.height-225
        if self.selected_component is None:
            self.draw_text("SELECT A COMPONENT",px,self.height-155,(205,195,240),self.heading_font)
            self.draw_text("Click a 3D component to inspect it.",px,self.height-125,(145,140,165),self.small_font)
            return
        li,ci=self.selected_component; layer=self.layers[li]; component=layer["components"][ci]
        if isinstance(component,dict):
            name=component.get("name","Unnamed component"); desc=component.get("description","No description available."); status=component.get("status","planned")
        else:name,desc,status=str(component),"No component description available.","planned"
        self.draw_text("COMPONENT INSPECTOR",px,py,(185,170,225),self.small_font)
        self.draw_text(name,px,py+29,(230,220,255),self.heading_font)
        self.draw_text(f"LAYER: {layer['name']}",px,py+64,(170,160,195),self.small_font)
        self.draw_text(f"STATUS: {status.replace('_',' ').upper()}",px,py+89,tuple(int(v*255) for v in STATUS_COLORS.get(status,MUTED)),self.small_font)
        lines=[]; current=""
        for word in desc.split():
            candidate=f"{current} {word}".strip()
            if len(candidate)>43:
                if current:lines.append(current)
                current=word
            else:current=candidate
        if current:lines.append(current)
        for i,line in enumerate(lines[:3]):self.draw_text(line,px,py+117+i*19,(170,165,190),self.small_font)

    def draw_hud(self):
        self.ctx.disable(moderngl.DEPTH_TEST); self.ctx.enable(moderngl.BLEND)
        self.ctx.blend_func=(moderngl.SRC_ALPHA,moderngl.ONE_MINUS_SRC_ALPHA)
        self.draw_text("OPENRAG  /  MASTER ARCHITECTURE",35,28,(224,216,255),self.title_font)
        self.draw_text("INTERACTIVE SYSTEM EXPLORER",37,62,(145,137,175),self.small_font)
        self.draw_text("SPACE  EXPLODE",37,self.height-74,(180,170,215),self.small_font)
        self.draw_text("1-6  ISOLATE LAYER",37,self.height-53,(180,170,215),self.small_font)
        self.draw_text("0  SHOW ALL     A  AUTO ROTATE     R  RESET",37,self.height-32,(180,170,215),self.small_font)
        if self.isolated_layer is None:self.draw_text("ALL LAYERS",self.width-180,35,(160,155,180),self.small_font)
        else:self.draw_text(f"ISOLATED: {self.layers[self.isolated_layer]['name']}",self.width-330,35,(195,174,255),self.heading_font)
        self.draw_info_panel(); self.ctx.disable(moderngl.BLEND); self.ctx.enable(moderngl.DEPTH_TEST)

    def select_component_at(self,pos):
        _,view=self.get_camera(); best,match=42.,None
        for li,layer in enumerate(self.layers):
            if self.isolated_layer is not None and li!=self.isolated_layer:continue
            for ci,_ in enumerate(layer["components"]):
                screen=self.project(self.component_position(li,ci),view)
                if screen:
                    distance=math.dist(pos,screen)
                    if distance<best:best,match=distance,(li,ci)
        self.selected_component=match

    def handle_events(self):
        for event in pygame.event.get():
            if event.type==pygame.QUIT:self.running=False
            elif event.type==pygame.VIDEORESIZE:
                self.width,self.height=max(1,event.w),max(1,event.h); self.ctx.viewport=(0,0,self.width,self.height)
            elif event.type==pygame.KEYDOWN:
                if event.key==pygame.K_ESCAPE:self.running=False
                elif event.key==pygame.K_SPACE:self.target_explode=0. if self.target_explode>.5 else 1.
                elif event.key==pygame.K_r:self.camera_yaw,self.camera_pitch,self.camera_distance=math.radians(-28),math.radians(25),15.5
                elif event.key==pygame.K_a:self.auto_rotate=not self.auto_rotate
                elif event.key==pygame.K_0:self.isolated_layer=None
                elif pygame.K_1<=event.key<=pygame.K_6:
                    index=event.key-pygame.K_1
                    if index<len(self.layers):self.isolated_layer,self.selected_component=index,None
            elif event.type==pygame.MOUSEBUTTONDOWN:
                if event.button==1:self.dragging,self.mouse_moved,self.last_mouse=True,False,event.pos
                elif event.button==4:self.camera_distance=max(8.,self.camera_distance-.8)
                elif event.button==5:self.camera_distance=min(28.,self.camera_distance+.8)
            elif event.type==pygame.MOUSEBUTTONUP and event.button==1:
                if not self.mouse_moved:self.select_component_at(event.pos)
                self.dragging=False
            elif event.type==pygame.MOUSEWHEEL:self.camera_distance=max(8.,min(28.,self.camera_distance-event.y*.7))
            elif event.type==pygame.MOUSEMOTION and self.dragging:
                dx,dy=event.pos[0]-self.last_mouse[0],event.pos[1]-self.last_mouse[1]
                if abs(dx)+abs(dy)>2:self.mouse_moved=True
                self.camera_yaw+=dx*.006
                self.camera_pitch=max(math.radians(-10),min(math.radians(75),self.camera_pitch+dy*.006))
                self.last_mouse=event.pos

    def render(self):
        elapsed=pygame.time.get_ticks()/1000.
        if self.auto_rotate and not self.dragging:self.camera_yaw+=.0018
        self.explode+=(self.target_explode-self.explode)*.075
        _,view=self.get_camera(); self.ctx.viewport=(0,0,self.width,self.height)
        self.ctx.clear(*BACKGROUND,1.,depth=1.)
        self.ctx.enable(moderngl.DEPTH_TEST); self.ctx.disable(moderngl.BLEND)
        self.draw_grid(view); self.draw_connections(view,elapsed); self.draw_spine(view,elapsed)
        self.draw_architecture(view,elapsed); self.draw_hud(); pygame.display.flip()

    def run(self):
        print("\nOPENRAG | INTERACTIVE 3D ARCHITECTURE\n---------------------------------------")
        print("Mouse click : Inspect component\nMouse drag  : Rotate\nMouse wheel : Zoom\nSPACE       : Explode / assemble\n1-6         : Isolate architecture layer\n0           : Show all layers\nA           : Toggle auto rotation\nR           : Reset camera\nESC         : Exit\n---------------------------------------\n")
        try:
            while self.running:self.handle_events(); self.render(); self.clock.tick(FPS)
        finally:self.shutdown()

    def shutdown(self):
        for texture,_,_ in self.text_cache.values():texture.release()
        for _,vao in self.connection_resources:vao.release()
        for buffer,_ in self.connection_resources:buffer.release()
        for resource in (self.box_vao,self.box_buffer,self.outline_vao,self.outline_buffer,self.grid_vao,self.grid_buffer,self.box_program,self.line_program,self.text_program):resource.release()
        pygame.quit()


def main():
    try:
        config=load_config(); print(f"Loaded architecture: {CONFIG_PATH}")
        OpenRAGRenderer(config).run(); return 0
    except KeyboardInterrupt:return 0
    except Exception as error:
        print(f"\nRenderer error: {error}",file=sys.stderr); return 1


if __name__=="__main__":raise SystemExit(main())
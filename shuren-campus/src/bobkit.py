#!/usr/bin/env python3
"""Small Bob-Pipe emitter shared by the campus model modules."""
import math


def local(cx, cy, rot, dx, dy):
    r = math.radians(rot)
    return (cx + dx * math.cos(r) - dy * math.sin(r),
            cy + dx * math.sin(r) + dy * math.cos(r))


M = {
    "wall": 'mat(color="#d9d2bd", roughness=0.86)',
    "wall_light": 'mat(color="#ece8dc", roughness=0.82)',
    "frame": 'mat(color="#eeeae0", roughness=0.72)',
    "base": 'mat(color="#777875", roughness=0.94)',
    "glass": 'mat(color="#385464", roughness=0.20, metallic=0.28)',
    "glass_light": 'mat("glass", color="#8fb1ba", roughness=0.16)',
    "fin": 'mat(color="#79534c", roughness=0.78)',
    "fin_orange": 'mat(color="#a76145", roughness=0.78)',
    "roof": 'mat(color="#575b5c", roughness=0.90)',
    "roof_light": 'mat(color="#a9aaa5", roughness=0.90)',
    "solar": 'mat(color="#263b53", roughness=0.28, metallic=0.42)',
    "concrete": 'mat(color="#b8b4aa", roughness=0.96)',
    "stone": 'mat(color="#d5cdbd", roughness=0.90)',
    "asphalt": 'mat(color="#41464a", roughness=0.96)',
    "white": 'mat(color="#f1f0e9", roughness=0.68)',
    "metal": 'mat(color="#727a7c", roughness=0.40, metallic=0.65)',
    "dark": 'mat(color="#303538", roughness=0.78)',
    "gold": 'mat(color="#b28a45", roughness=0.42, metallic=0.55)',
    "yellow": 'mat(color="#e7b928", roughness=0.46, metallic=0.25)',
    "grass": 'mat(color="#73945c", roughness=1)',
    "hedge": 'mat(color="#426d3d", roughness=1)',
    "trunk": 'mat(color="#62503a", roughness=1)',
    "leaves": 'mat(color="#3f7147", roughness=0.96)',
    "leaves2": 'mat(color="#577f49", roughness=0.96)',
    "track": 'mat(color="#a65349", roughness=0.96)',
    "court_green": 'mat(color="#328267", roughness=0.94)',
    "court_red": 'mat(color="#b55047", roughness=0.94)',
    "court_blue": 'mat(color="#387b9c", roughness=0.90)',
    "water": 'mat("water", color="#729da7", roughness=0.12, shader="ripple", scale=3, bump=3)',
}


class Scene:
    def __init__(self):
        self.lines = ["# Phase 4 refined campus - modular Bob-Pipe scene"]
        self.counter = 0

    def name(self, prefix):
        self.counter += 1
        safe = "".join(c if c.isalnum() or c == "_" else "_" for c in prefix)
        return f"{safe}_{self.counter}"

    def emit(self, line):
        self.lines.append(line)

    def box(self, prefix, cx, cy, w, d, z0, h, rot, mat, rx=0, ry=0):
        n = self.name(prefix)
        self.emit(f"{n} = box({w:.3f}, {d:.3f}, {h:.3f}) | move(0, 0, {z0 + h / 2:.3f}) "
                  f"| rot({rx:.2f}, {ry:.2f}, {rot:.2f}) | move({cx:.3f}, {cy:.3f}, 0) | {mat}")
        return n

    def boxes(self, prefix, w, d, h, points, rot, mat, cx=0, cy=0):
        """Instanced boxes; points are local (x,y,z-bottom), then rotated/moved."""
        if not points:
            return
        pts = ", ".join(f"({x:.2f}, {y:.2f}, {z:.2f})" for x, y, z in points)
        self.emit(f"{self.name(prefix)} = box({w:.3f}, {d:.3f}, {h:.3f}, z0=0, at=[{pts}]) "
                  f"| rot(0, 0, {rot:.2f}) | move({cx:.3f}, {cy:.3f}, 0) | {mat}")

    def cyl(self, prefix, cx, cy, r, h, z0, mat, rot=0, rx=0, ry=0):
        self.emit(f"{self.name(prefix)} = cyl({r:.3f}, {h:.3f}) | move(0, 0, {z0 + h / 2:.3f}) "
                  f"| rot({rx:.2f}, {ry:.2f}, {rot:.2f}) | move({cx:.3f}, {cy:.3f}, 0) | {mat}")

    def cyls(self, prefix, r, h, points, mat):
        if not points:
            return
        pts = ", ".join(f"({x:.2f}, {y:.2f}, {z:.2f})" for x, y, z in points)
        self.emit(f"{self.name(prefix)} = cyl({r:.3f}, {h:.3f}, z0=0, at=[{pts}]) | {mat}")

    def spheres(self, prefix, r, points, mat, subdiv=1):
        if not points:
            return
        pts = ", ".join(f"({x:.2f}, {y:.2f}, {z:.2f})" for x, y, z in points)
        self.emit(f"{self.name(prefix)} = icosphere({r:.3f}, subdiv={subdiv}, at=[{pts}]) | {mat}")

    def tube(self, prefix, points, r, mat, closed=False):
        pts = list(points)
        if closed and pts and pts[0] != pts[-1]:
            pts.append(pts[0])
        value = ", ".join(f"({x:.3f}, {y:.3f}, {z:.3f})" for x, y, z in pts)
        self.emit(f"{self.name(prefix)} = tube([{value}], r={r:.3f}) | {mat}")

    def beam(self, prefix, a, b, r, mat):
        self.tube(prefix, [a, b], r, mat)

    def panel(self, prefix, cx, cy, w, h, z0, rot, texture, side=-1, thickness=0.07):
        """Vertical UV-mapped OBJ quad; local outward normal is -Y."""
        self.emit(f'{self.name(prefix)} = load("refs/generated/uv_quad.obj") | scale({w:.3f}, {h:.3f}, 1) '
                  f'| rot(90, 0, {rot:.2f}) | move({cx:.3f}, {cy:.3f}, {z0 + h / 2:.3f}) '
                  f'| mat(texture="{texture}", uv=true, roughness=0.64)')

    def text(self, prefix, text, cx, cy, size, z0, rot, mat, depth=0.05, rx=90):
        self.emit(f'{self.name(prefix)} = text3d("{text}", size={size:.3f}, depth={depth:.3f}) '
                  f'| rot({rx:.2f}, 0, {rot:.2f}) | move({cx:.3f}, {cy:.3f}, {z0:.3f}) | {mat}')

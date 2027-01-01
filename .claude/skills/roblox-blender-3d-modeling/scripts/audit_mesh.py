"""Read-only evaluated mesh report for Blender.
Run: blender --background asset.blend --python-exit-code 1 --python audit_mesh.py -- --limit 20000
Use the correct asset-category limit. Default scope is selected mesh objects;
pass --all to inspect all mesh objects in the active scene.
"""
import argparse
import json
import sys
import bpy

def main():
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=20000)
    parser.add_argument("--all", action="store_true")
    opts = parser.parse_args(args)
    if opts.limit <= 0:
        parser.error("limit must be positive")
    graph = bpy.context.evaluated_depsgraph_get()
    objects = bpy.context.scene.objects if opts.all else bpy.context.selected_objects
    results = []
    for obj in objects:
        if obj.type != "MESH":
            continue
        evaluated = obj.evaluated_get(graph)
        mesh = evaluated.to_mesh()
        try:
            mesh.calc_loop_triangles()
            triangles = len(mesh.loop_triangles)
            edges = {}
            for face in mesh.polygons:
                for edge in face.edge_keys:
                    key = tuple(sorted(edge))
                    edges[key] = edges.get(key, 0) + 1
            counts = {
                "object": obj.name,
                "triangles": triangles,
                "over_budget": triangles > opts.limit,
                "degenerate_faces": sum(p.area <= 1e-12 for p in mesh.polygons),
                "boundary_edges": sum(v == 1 for v in edges.values()),
                "nonmanifold_shared_edges": sum(v > 2 for v in edges.values()),
                "scale": list(obj.scale),
                "negative_world_determinant": obj.matrix_world.to_3x3().determinant() < 0,
                "uv_layers": len(mesh.uv_layers),
                "materials": len(mesh.materials),
            }
            results.append(counts)
        finally:
            evaluated.to_mesh_clear()
    print(json.dumps({"triangle_limit": opts.limit, "meshes": results}, indent=2))
    if not results:
        raise RuntimeError("No mesh objects in selected scope")
    if any(r["over_budget"] or r["degenerate_faces"] for r in results):
        raise RuntimeError("Mesh audit failed: budget or degenerate faces")
    # Boundary edges can be intentional. This audit does not prove normals,
    # UV overlap, skinning correctness or Studio importer compatibility.

if __name__ == "__main__":
    main()

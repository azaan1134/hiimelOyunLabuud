from shapely.geometry import Point
from collections import defaultdict
import geopandas as gpd

def load_shapefile(path):
    gdf = gpd.read_file(path)
    gdf = gdf.explode(index_parts=True)
    gdf = gdf[gdf.geometry.geom_type == 'LineString']
    edges = [list(geom.coords) for geom in gdf.geometry]
    print(f"{len(edges)} edge ачаалагдлаа")
    return edges

def build_graph(edges):
    graph = defaultdict(dict)
    all_points_set = set()
    for edge_coords in edges:
        for i in range(len(edge_coords)-1):
            a = tuple(edge_coords[i])
            b = tuple(edge_coords[i+1])
            weight = Point(a).distance(Point(b))
            graph[a][b] = weight
            graph[b][a] = weight
            all_points_set.add(a)
            all_points_set.add(b)
    return graph, all_points_set, all_points_set

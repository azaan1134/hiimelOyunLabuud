from flask import Flask, render_template, request, jsonify
import os
import pickle
import geopandas as gpd
from shapely.geometry import Point, LineString
from collections import defaultdict
import numpy as np
from scipy.spatial import KDTree
from algorithms.bfs import bfs
from algorithms.dfs import dfs
from algorithms.dijkstra import dijkstra
from utils.shapefile_loader import load_shapefile, build_graph

app = Flask(__name__)

shapefile_path = os.path.join('data', 'ub_roads.shp')
graph_cache = os.path.join('data', 'graph_cache.pkl')
kdtree_cache = os.path.join('data', 'kdtree_cache.pkl')

graph = defaultdict(dict)
all_points = set()
main_component = set()
kdtree = None
points_array = None

# Кэш ашиглах эсвэл шинэ граф үүсгэх
if os.path.exists(graph_cache) and os.path.exists(kdtree_cache):
    try:
        with open(graph_cache, 'rb') as f:
            graph, all_points, main_component = pickle.load(f)
        with open(kdtree_cache, 'rb') as f:
            kdtree, points_array = pickle.load(f)
        print("Кэшээс ачааллаа")
    except:
        graph, all_points, main_component = build_graph(load_shapefile(shapefile_path))
else:
    edges = load_shapefile(shapefile_path)
    graph, all_points, main_component = build_graph(edges)
    os.makedirs('data', exist_ok=True)
    with open(graph_cache, 'wb') as f:
        pickle.dump((graph, all_points, main_component), f)
    points_array = np.array(list(all_points))
    kdtree = KDTree(points_array)
    with open(kdtree_cache, 'wb') as f:
        pickle.dump((kdtree, points_array), f)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/route', methods=['POST'])
def route():
    data = request.get_json()
    method = data.get('method', 'dijkstra').lower()
    start = np.array(data['start'])
    end = np.array(data['end'])

    _, idx_start = kdtree.query(start)
    _, idx_end = kdtree.query(end)
    start_node = tuple(points_array[idx_start])
    end_node = tuple(points_array[idx_end])

    if method == 'bfs':
        path_nodes = bfs(graph, start_node, end_node)
    elif method == 'dfs':
        path_nodes = dfs(graph, start_node, end_node)
    else:
        path_nodes = dijkstra(graph, start_node, end_node)

    if not path_nodes:
        return jsonify({'error': 'Зам олдсонгүй'})

    line = LineString(path_nodes)
    return jsonify({'type':'Feature','geometry':line.__geo_interface__,'properties':{'method':method}})

if __name__ == '__main__':
    app.run(debug=True)

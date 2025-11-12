const map = L.map('map').setView([47.918, 106.917], 13);
L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png',{attribution:'© OpenStreetMap'}).addTo(map);

let points = [], pathLayers = {}, markerLayer = L.layerGroup().addTo(map);

function onMapClick(e){
    if(points.length >=2) return;
    const marker = L.marker(e.latlng).addTo(markerLayer);
    points.push([e.latlng.lng, e.latlng.lat]);
    if(points.length===2) alert("2 цэг сонгогдлоо. Алгоритм сонгоно уу!");
}
map.on('click', onMapClick);

const algoCtrl = L.control({position:'topright'});
algoCtrl.onAdd = function(map){
    const div = L.DomUtil.create('div','algo-control');
    div.innerHTML = `
        <button id="btn-dijkstra">Dijkstra</button>
        <button id="btn-bfs">BFS</button>
        <button id="btn-dfs">DFS</button>
    `;
    return div;
};
algoCtrl.addTo(map);

const colors = { 'dijkstra':'blue', 'bfs':'green', 'dfs':'red' };

document.addEventListener('click', e=>{
    if(e.target.id.startsWith('btn-')){
        if(points.length<2){ alert("Эхлээд 2 цэг сонгоно уу!"); return; }
        const method = e.target.id.replace('btn-','');
        fetch('/route',{
            method:'POST',
            headers:{'Content-Type':'application/json'},
            body: JSON.stringify({start:points[0], end:points[1], method})
        })
        .then(res=>res.json())
        .then(data=>{
            if(data.error) alert(data.error);
            else{
                if(pathLayers[method]) map.removeLayer(pathLayers[method]);
                pathLayers[method] = L.geoJSON(data, {style:{color: colors[method], weight:5}}).addTo(map);
            }
        });
    }
});

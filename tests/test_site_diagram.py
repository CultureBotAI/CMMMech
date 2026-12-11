"""Check the rendered graph, its directed paths and links using neutral examples."""
from xml.etree import ElementTree

from jinja2 import Environment, PackageLoader, select_autoescape

from cmmmech.site_diagram import diagram_layout


def test_graph_links_and_direction():
    nodes = [{"id": key, "label": label} for key, label in
             (("later", "Final <state>"), ("first", "Initial state"), ("other", "Other state"))]
    edges = [{"source": a, "target": b, "predicate": relation} for a, b, relation in
             (("first", "later", "leads_to"), ("first", "later", "marks"),
              ("other", "later", "affects"), ("later", "other", "feeds_back"),
              ("other", "other", "repeats"))]
    graph = {"id": "example", "name": "Example graph", "nodes": nodes, "edges": edges}
    env = Environment(loader=PackageLoader("cmmmech", "templates"), autoescape=select_autoescape(["html"]))
    env.filters["diagram_layout"] = diagram_layout
    markup = env.get_template("causal_diagram.html").render(cg=graph, prefix="sample")
    svg = ElementTree.fromstring(markup).find("{*}div/{*}svg")
    assert svg is not None and svg.get("aria-labelledby") == "sample-title sample-desc"
    assert "&lt;state&gt;" in markup
    boxes = {node.get("href"): node.find("{*}rect") for node in svg.findall("{*}a[@class='causal-box']")}
    links = svg.findall("{*}a[@class='causal-arrow']")
    assert len(boxes) == len(nodes) and len(links) == len(edges)
    paths = []
    for position, (link, edge) in enumerate(zip(links, edges, strict=True), 1):
        assert link.get("href") == f"#sample-edge-{position}"
        source, target = edge["source"], edge["target"]
        path = link.find("{*}path")
        assert (path.get("data-source"), path.get("data-target")) == (source, target)
        assert path.get("marker-end") == "url(#sample-arrow)"
        assert link.find("{*}text").text == edge["predicate"].replace("_", " ")
        coordinates = path.get("d").replace("M", "").replace("H", "").replace("V", "").split()
        for endpoint, coordinate in ((source, coordinates[1]), (target, coordinates[3])):
            rect = boxes[f"#causal-node-example-{endpoint}"]
            assert int(rect.get("y")) < int(coordinate) < int(rect.get("y")) + int(rect.get("height"))
        paths.append(path.get("d"))
    assert len(set(paths)) == len(paths)

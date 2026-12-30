---
title: Graphs
subtitle: Points, lines and paths, and a matrix that knows everything about them
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Starting point

Chapter 19 ended with a figure: 23 people as points and one line for each pair, 253 in all. If you only join the pairs who know each other, or the cities with a direct road, you get a different drawing, with fewer lines.

That drawing is a **graph**. The points are called **vertices**, and the lines are called **edges**. What matters isn't where the points are drawn, but who is joined to whom.

## The question

How do you store a graph in a program? How do you find the shortest path between two vertices? And what do graphs have to do with the matrices and polynomials of the previous chapters?

## The idea

- A graph can be stored as a **dictionary of neighbors**: each vertex comes with the list of the vertices it's joined to.
- **Breadth-first search** (BFS) finds the distances from a vertex: first its neighbors, then the neighbors of its neighbors…
- Sage has the class **`Graph`** and a catalog of famous graphs, **`graphs`**. With them, counting, finding paths or comparing graphs takes a single line.
- The **adjacency matrix** turns the graph into a matrix of 0s and 1s. Its powers, its characteristic polynomial and its determinant count things about the graph.

## Building it

### 1 · Breadth-first search

Six vertices, from A to F, and seven edges. The dictionary `neighbors` says, for each vertex, who it's joined to. Each edge appears twice: A has B in its list, and B has A in its own.

The search uses a **queue**: a list where you join at the end and leave from the front. The first to arrive is the first to be served.

:::{tip} Predict
A is at distance 0 from itself. B and C are at distance 1. How far away is F?
:::

```{code-cell} sage
neighbors = {'A': ['B', 'C'], 'B': ['A', 'D'], 'C': ['A', 'D', 'E'], 'D': ['B', 'C', 'F'], 'E': ['C', 'F'], 'F': ['D', 'E']}
dist = {'A': 0}
queue = ['A']
while queue:
    u = queue.pop(0)
    for v in neighbors[u]:
        if v not in dist:
            dist[v] = dist[u] + 1
            queue.append(v)
dist
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/20-graphs-1.json","config":{"titulo":"First the neighbors, then the neighbors of the neighbors","etiqueta":"breadth-first search · queue · dictionary","idea":"The queue starts with A. Each time, the first one leaves, and its neighbors that don't have a distance yet join at the end, with a distance one greater. When it's over, dist says how far each vertex is from A: F is at distance 3.","columnas":[],"fila_en":"cada_linea","mostrar_tipos":true}}
```

- A leaves, and B and C join, with distance `1`.
- B leaves. A already has a distance, so only D joins, with distance `2`.
- C leaves. A and D already have a distance: only E joins, with `2`.
- D leaves, and F joins, with `3`. The rest don't add anything else, and the queue empties.
- The last line prints `{'A': 0, 'B': 1, 'C': 1, 'D': 2, 'E': 2, 'F': 3}`.

Since the queue serves in order of arrival, the vertices leave sorted by distance: first those at distance 1, then those at 2… That is why the first time you reach a vertex, you reach it by the shortest path.

This program uses only dictionaries, lists and integers: the lab runs all of it in the browser.

### 2 · The same graph in Sage

With `Graph`, you only need to write each edge once: Sage knows that an edge joins both vertices.

```{code-cell} sage
G = Graph({'A': ['B', 'C'], 'B': ['D'], 'C': ['D', 'E'], 'D': ['F'], 'E': ['F']})
G.order()
G.size()
G.degree('C')
G.shortest_path('A', 'F')
G.distance('A', 'F')
G.plot(layout='circular')
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/20-graphs-2.json","config":{"titulo":"A Sage graph","etiqueta":"Graph · order · shortest_path","idea":"G has 6 vertices and 7 edges, and C is joined to 3 vertices. The shortest path from A to F goes through B and D, and it has 3 edges, the same distance as in the breadth-first search. And G.plot draws it.","columnas":[],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `G.order()` prints `6`: the **order** is the number of vertices.
- `G.size()` prints `7`: the **size** is the number of edges.
- `G.degree('C')` prints `3`: the **degree** of a vertex is the number of edges that meet at it.
- `G.shortest_path('A', 'F')` prints `['A', 'B', 'D', 'F']`, and `G.distance('A', 'F')` prints `3`, like `dist['F']` in section 1. Sage does a breadth-first search too, but from A and from F at the same time, until they meet (its algorithm is called `BFS_Bid`, for *bidirectional*).
- `G.plot(layout='circular')` draws the graph with the vertices in a circle. Without `layout`, Sage places them with a bit of randomness, and the drawing may change from one time to the next. But the graph is the same: all that matters is who is joined to whom.

**Trap:** `G.order()`, `G.size()` and `G.distance('A', 'F')` give **Python** integers, not Sage ones. And the label on `G` isn't a parent, like ZZ or QQ, but its class, `Graph`. What this chapter leaves open comes from there.

### 3 · Counting edges: the handshake

If each person in a room of 23 shakes hands with everyone else, how many handshakes are there? It's the **complete graph** on 23 vertices, where every pair is joined.

```{code-cell} sage
K = graphs.CompleteGraph(23)
K.size()
sum(K.degree()) == 2*K.size()
M = Graph({'A': ['B', 'B', 'C', 'C', 'D'], 'B': ['D'], 'C': ['D']}, multiedges=True)
M.degree()
M.is_eulerian()
M.plot(layout='circular')
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/20-graphs-3.json","config":{"titulo":"Every edge, two ends","etiqueta":"complete graph · degrees · Königsberg","idea":"K₂₃ has 253 edges, the 253 pairs from the birthday problem. The sum of the degrees is twice the number of edges, because each edge is counted from both ends. In Königsberg, all four degrees are odd: there is no walk that crosses each bridge exactly once.","columnas":[],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `K.size()` prints `253` = binomial(23, 2): the pairs in the birthday problem from chapter 19.
- Each of the 23 vertices has degree 22, and 23·22 = 506 = 2·253. `sum(K.degree()) == 2*K.size()` prints `True`.
- This is the **handshaking lemma**: the sum of the degrees is twice the number of edges, in any graph, because each edge is counted once from each end.

`M` is the city of **Königsberg** in 1736: A is the island in the center, B and C the two banks, D the other island, and each edge is a bridge. There are two bridges between A and B, and another two between A and C: that is why we need `multiedges=True`, which allows repeated edges.

- `M.degree()` prints `[5, 3, 3, 3]`: all four degrees are odd.
- `M.is_eulerian()` prints `False`: there is no walk that crosses each bridge exactly once and returns to the starting point.

Euler proved it like this. Every time the walk passes through a place, it comes in over one bridge and goes out over another: it uses up the bridges two by two. So all the degrees would have to be even. If you're allowed to end somewhere else, there can be two places with an odd degree, the start and the finish, but not four (exercise 8).

### 4 · The adjacency matrix

The **Petersen graph** has 10 vertices, each with degree 3, and it's famous because it serves as a counterexample to many conjectures. Its **adjacency matrix** `A` has a 1 in row *i*, column *j*, if vertices *i* and *j* are joined, and a 0 if they aren't.

```{code-cell} sage
P = graphs.PetersenGraph()
A = P.adjacency_matrix()
A2 = A^2
A2[0, 0]
A3 = A2*A
A3[0, 1]
p = A.charpoly()
p.factor()
P.spanning_trees_count()
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/20-graphs-4.json","config":{"titulo":"A matrix that counts walks","etiqueta":"adjacency · charpoly · trees","idea":"The entry (i, j) of Aᵏ counts the walks of k steps from i to j. From 0 to 0 there are 3 with two steps: going to a neighbor and coming back. The characteristic polynomial is (x − 3)(x + 2)⁴(x − 1)⁵, and the graph has 2000 spanning trees.","columnas":[],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `A` is a 10×10 matrix of integers, in `Mat(10×10, ZZ)`. `A2 = A^2` and `A3 = A2*A` are calculated by **FLINT**, like the matrices of integers in chapter 12.
- The entry (*i*, *j*) of `A^k` counts the **walks of *k* steps** from vertex *i* to vertex *j*. `A2[0, 0]` prints `3`: the three walks that go from 0 to one of its 3 neighbors and come back.
- `A3[0, 1]` prints `5`: there are 5 walks of three steps from vertex 0 to vertex 1.
- `p = A.charpoly()` is a polynomial in ZZ[x] of degree 10. **LinBox** calculates it, because the matrix is over ZZ (the one in chapter 16, over QQ, was FLINT's job).
- `p.factor()` prints `(x - 3) * (x + 2)^4 * (x - 1)^5`. This time **NTL** factors it: for polynomials in ZZ[x] of degree less than 30, Sage chooses this library.
- The eigenvalues are 3, −2 (four times) and 1 (five times). The 3 is the degree: in a graph where every vertex has degree *d*, *d* is always an eigenvalue.
- `P.spanning_trees_count()` prints `2000`. A **spanning tree** is a way of keeping 9 of the 15 edges without forming any cycles and without leaving any vertex out.

To count them, Sage uses **Kirchhoff's theorem**: the number of spanning trees is the determinant of a 9×9 matrix of integers, which FLINT calculates. The eigenvalues give the same number: (1/10)·5⁴·2⁵ = 2000.

::::{div}
:class: afondo
### 5 · Two graphs that are the same

The **Kneser graph** K(5, 2) is built in a different way. Its vertices are the pairs from {1, 2, 3, 4, 5}, binomial(5, 2) = 10, and two pairs are joined if they have no number in common.

```{code-cell} sage
P = graphs.PetersenGraph()
K = graphs.KneserGraph(5, 2)
K.order()
K.size()
K.neighbors(Set([1, 2]))
K.is_isomorphic(P)
P.automorphism_group().order()
```

```{anywidget} ../widgets/traza-sage.mjs
{"archivo":"datos/trazas/20-graphs-5.json","config":{"titulo":"Petersen, in disguise","etiqueta":"Kneser · isomorphism · symmetries","idea":"K(5, 2) has 10 vertices and 15 edges, like Petersen. And it's more than a resemblance: there is a way of renaming its vertices that turns one into the other. Petersen has 120 symmetries, as many as there are ways to reorder 1, 2, 3, 4 and 5.","columnas":[],"fila_en":"cada_linea","mostrar_tipos":true,"solo_sage":true}}
```

- `K.order()` prints `10`, and `K.size()` prints `15`.
- `K.neighbors(Set([1, 2]))` prints `[{3, 4}, {3, 5}, {4, 5}]`: the pairs that contain neither 1 nor 2. Each vertex has degree binomial(3, 2) = 3, as in Petersen.
- `K.is_isomorphic(P)` prints `True`. Two graphs are **isomorphic** if you can rename the vertices of one to get exactly the other.
- `P.automorphism_group().order()` prints `120`. A **symmetry** of the graph (an *automorphism*) is a renaming that leaves it the same, and the Petersen graph has 120.

In K(5, 2) you can see all 120 without doing any calculation. If you reorder the numbers 1, 2, 3, 4 and 5 (5! = 120 ways, chapter 19), the disjoint pairs are still disjoint. Each reordering moves the vertices around and leaves the graph the same.

What `automorphism_group` returns is a **permutation group**. Sage has a whole area devoted to groups, and their order is calculated by the program behind many of them: **GAP**, which is introduced in chapter 24.
::::

:::{admonition} The same idea in three languages
:class: seealso
Graphs (checked with Sage 10.8, NetworkX 3.7 and Julia 1.13 with Graphs.jl 1.15):

| | Sage | Python with NetworkX | Julia with Graphs.jl |
|---|---|---|---|
| Building it | `Graph({'A': ['B', 'C'], …})` | `nx.Graph({'A': ['B', 'C'], …})` | `g = SimpleGraph(6)` and `add_edge!(g, 1, 2)`…: the vertices are 1, 2, …, 6 |
| Vertices and edges | `G.order()` and `G.size()` give `6` and `7` | `G.number_of_nodes()` and `G.number_of_edges()` give `6` and `7` | `nv(g)` and `ne(g)` give `6` and `7` |
| Shortest path | `G.shortest_path('A', 'F')` gives `['A', 'B', 'D', 'F']` | `nx.shortest_path(G, 'A', 'F')`, the same | `enumerate_paths(dijkstra_shortest_paths(g, 1), 6)` gives `[1, 2, 4, 6]` |
| Distances | `G.distance('A', 'F')` gives `3` | `nx.shortest_path_length(G, 'A', 'F')` gives `3` | `gdistances(g, 1)` gives `[0, 1, 1, 2, 2, 3]` |
| Königsberg | `M.is_eulerian()` gives `False` | `nx.is_eulerian(nx.MultiGraph(…))` gives `False` | `SimpleGraph` doesn't allow repeated edges: the second `add_edge!` gives `false` |
| Spanning trees of Petersen | `spanning_trees_count()` gives `2000` | `nx.number_of_spanning_trees(nx.petersen_graph())` gives `1999.9999999999998` | it has no function to count them |

NetworkX counts the trees with decimals: its determinant has a rounding error, like the `0.1 + 0.2` in chapter 1. Sage does it with FLINT integers and gives exactly 2000.
:::

## Connections

- The complete graph on 23 vertices has binomial(23, 2) = 253 edges: the pairs in the birthday problem from chapter 19.
- The adjacency matrix is a matrix of integers like those in chapter 12, and its characteristic polynomial and its eigenvalues are the ones from chapter 16.
- Factoring the characteristic polynomial connects with chapter 18. But this time it's in ZZ[x], and NTL does it, not PARI.
- The 120 symmetries of the Petersen graph are the 5! = 120 permutations from chapter 19.

## What is still missing

Up to now, every Sage value has carried a label: `ZZ`, `QQ`, `GF(7)`, `QQ[x]`, `Mat(10×10, ZZ)`… That label is its **parent**, the set it belongs to. But `G` has no parent, and its label is its class, `Graph`. And `G.order()` gives a Python integer, not one in ZZ.

What exactly is a parent? Why do an integer and a matrix have one, when a graph doesn't? And what does Sage do when you add two things with different parents, like `1 + 1/2`? That is Part V, which starts with chapter 21, **Parents and elements**.

## Exercises

1. **A hexagon.** With `C = graphs.CycleGraph(6)`, what do `C.order()` and `C.size()` give?

2. **Ten people.** What does `graphs.CompleteGraph(10).size()` give? And what is the sum of its degrees?

3. **No crossings.** A graph is **planar** if it can be drawn without any edges crossing. What do `graphs.CompleteGraph(4).is_planar()` and `graphs.CompleteGraph(5).is_planar()` give?

4. **Coloring.** The **chromatic number** is the smallest number of colors you need to paint the vertices so that no two neighbors have the same color. What does `chromatic_number()` give for `graphs.CycleGraph(5)`, `graphs.CycleGraph(6)` and `graphs.PetersenGraph()`?

5. **Trees of K₄.** What does `graphs.CompleteGraph(4).spanning_trees_count()` give?

6. **Trace by hand.** In the program from section 1, start at F: `dist = {'F': 0}` and `queue = ['F']`. What does the last line print?

::::{div}
:class: afondo
7. **Cayley's formula.** What does `spanning_trees_count()` give for `graphs.CompleteGraph(5)` and `graphs.CompleteGraph(6)`? Compare the results with 5³ and 6⁴.

8. **One fewer bridge.** In the program from section 3, add `M.delete_edge('A', 'B')` after creating `M`. What do `M.degree()`, `M.is_eulerian()` and `M.is_eulerian(path=True)` give?
::::

## Answers

1. `6` and `6`: the cycle on 6 vertices has 6 edges, and each vertex has degree 2.
2. `45` = binomial(10, 2). The sum of the degrees is 10·9 = `90`, twice 45.
3. `True` and `False`: K₄ can be drawn without crossings, as a triangle with a point in the middle; K₅ can't.
4. `3`, `2` and `3`. An even cycle can be painted by alternating two colors; an odd one needs a third.
5. `16` = 4²: there are 16 ways to keep 3 of the 6 edges of K₄ so that they join the 4 vertices without cycles.
6. `{'F': 0, 'D': 1, 'E': 1, 'B': 2, 'C': 2, 'A': 3}`: edges work in both directions, and A is at distance 3 from F.

::::{div}
:class: afondo
7. `125` = 5³ and `1296` = 6⁴. This is **Cayley's formula**: the complete graph on *n* vertices has *n*ⁿ⁻² spanning trees.
8. `[4, 2, 3, 3]`, `False` and `('C', 'D')`. Now there are only two places with an odd degree: you can't return to the starting point, but there is a walk that crosses each bridge once, from C to D.
::::

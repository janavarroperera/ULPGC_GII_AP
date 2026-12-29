# ORD-2025: Python: Código de Huffman

**Ficheros requeridos**: ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") main.py, ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") solve.py, ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") minigraph.py ( [Descargar](https://aep27.ulpgc.es/mod/vpl/views/downloadrequiredfiles.php?id=168392))  
 **Número máximo de ficheros**: 4  
 **Tipo de trabajo**:  Individual  

![](img/2_sketch_(3).png)

![](img/3_sketch_(6).png)

## Ficheros requeridos

#### python main.py

```
1

2

3

4

5

6

7

8

9

10

11

12

from solve import *

first_line = input().split()

num_lines  = int(first_line[0])

input_list = []

for j in range(num_lines):

input_list.append(input())

num_bits = solve(input_list)

print(f"num_bits = {num_bits}")

הההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההה

XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
```

#### python solve.py

```
1

2

3

4

5

6

7

8

9

10

11

12

13

14

15

16

17

18

19

20

21

22

# Programa en la función solve() código que, utilizando algoritmo

# de huffman explicado en clase de teoría, calcule el mínimo número

# de bits necesarios para codificar un mensaje de texto.

#

#   Ejemplo de entrada

#   ------------------                        Salida

#     1        <---- numero de lineas         ------

#     ab                                    num_bits = 2

#

# Sugerencia de pasos para el código de la función:

# 1) Calcular la frecuencia de cada letra del mensaje (el espacio es una letra)

# 2) Utilizando la frecuencia construir el árbol binario para el código de huffman

# 3) Recorrer el árbol asignando el código de huffman a cada letra

# 4) Utilizando el código de huffman, calcular la longitud total en bits del texto

# --------------------------------------------------------------------------------

def solve(input_list):

#  Resuelve el ejercicio aquí

#  ...

return 0

הההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההה

XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
```

#### python minigraph.py

```
1

2

3

4

5

6

7

8

9

10

11

12

13

14

15

16

17

18

19

20

21

22

23

24

25

26

27

28

29

30

31

32

33

34

35

36

37

38

39

40

41

42

43

44

45

46

47

48

49

50

51

52

53

54

55

56

57

58

59

60

61

62

63

64

65

66

67

68

69

70

71

72

73

74

75

76

77

78

79

80

81

82

83

84

85

86

87

88

89

90

91

92

93

94

95

96

97

98

99

100

101

102

103

104

105

106

107

108

109

110

111

112

113

114

115

116

117

118

119

120

121

122

123

124

125

126

127

128

129

130

131

132

133

134

135

136

137

138

139

140

141

142

143

144

145

146

147

148

149

150

151

152

153

154

155

156

157

158

159

160

161

162

163

164

165

166

167

168

169

170

171

172

173

174

175

176

177

178

179

180

181

182

183

184

185

186

187

188

189

190

191

192

193

194

195

196

197

198

199

200

201

202

203

204

205

206

207

208

209

210

211

212

213

214

215

216

217

218

219

220

221

222

223

224

225

226

227

228

229

230

231

232

233

234

235

236

237

238

239

240

241

242

243

244

245

246

247

248

249

250

251

252

253

254

255

256

257

258

259

260

261

262

263

264

265

266

267

268

269

270

271

272

273

274

275

276

277

278

279

280

281

282

283

284

285

286

287

288

289

290

291

292

293

294

295

296

297

298

299

300

301

302

303

304

305

306

307

308

309

310

311

312

313

314

315

316

317

318

319

320

321

322

323

324

325

326

327

328

329

330

331

332

333

334

335

336

337

338

339

340

341

342

343

344

345

346

347

348

349

350

351

352

353

354

355

356

357

358

359

360

361

362

363

364

365

366

367

368

369

370

371

372

373

374

375

376

377

378

379

380

381

382

383

384

385

# ---------------- MiniGraph (mini NetworkX Cheat Sheet)

#

# import minigraph as nx

#

# G = nx.Graph()                  # Crear un grafo

# G = nx.DiGraph()                # Crear un digrafo

#

# G.add_node(u)                   # Añadir un vertice al grafo

# G.add_edge(u,v)                 # Añadir una arista al grafo

# G.add_edge(u,v,weight=w)        # Añadir una arista con peso

#

# G.number_of_nodes()             # Número de vertices del grafo

# G.number_of_edges()             # Número de aristas del grafo

#

# G.nodes()                       # Vértices del grafo

# G.edges()                       # Aristas del grafo

# G.edges(data=True)              # Aristas del grafo con su peso

# G.edges(u)                      # Aristas del vértice u

# G.edges(u, data=True)           # Aristas del vértice u con su peso

#

# edge[2]['weight']               # Peso de la arista ‘edge’ del grafo

# G.edges[(u,v)][‘weight’]        # Peso de una arista

#

# G.neighbors(u)                  # Vecinos del vértice u en grafo no dirigido

# G.successors(u) G.neighbors(u). # Sucesores del vértice u en grafo dirigido

# G.predecessors(u)               # Predecesores del vértice u en grafo dirigido

#

# G.degree(u)     # Número de aristas del vértice u en grafo no-dirigido

# G.in_degree(u)  # Número de aristas de entrada del vértice u en grafo dirigido

# G.in_degree(u)  # Número de aristas de salida del vértice u en grafo dirigido

#

# ----------------------------------------------------------------------- Graph

class Graph():

def __init__(self):

self.graph = MiniGraph()

def add_node(self, nodeid):

self.graph.add_node (nodeid)

def add_edge(self, u, v, weight=None):

if not weight:

self.graph.add_edge (u, v, data={}, directed=False)

else:

self.graph.add_edge (u, v, data={'weight':weight}, directed=False)

def number_of_nodes(self):

return len(self.graph.nodes())

def number_of_edges(self):

return len(self.graph.edges())

def nodes(self):

return [id for id,_ in self.graph.nodes()]

def edges(self, u=None, data=False):

if (not u) and (not data):

return [(u,v) for u,v,_,_,_ in self.graph.edges()]

elif not u and data:

return [(u,v,d) for u,v,_,d,_ in self.graph.edges()]

elif u and not data:

return [(u1,v1) for u1,v1,_,d,_ in self.graph.edges() if u1==u] + \

[(v1,u1) for u1,v1,_,d,_ in self.graph.edges() if v1==u]

else:

return [(u1,v1,d) for u1,v1,_,d,_ in self.graph.edges() if u1==u] + \

[(v1,u1,d) for u1,v1,_,d,_ in self.graph.edges() if v1==u]

def neighbors(self, u):

return list(set([v1 for u1,v1,_,_,_ in self.graph.edges() if u1==u] + \

[u1 for u1,v1,_,_,_ in self.graph.edges() if v1==u]))

def degree(self, u):

return self.graph.degree(u)

# --------------------------------------------------------------------- DiGraph

class DiGraph():

def __init__(self):

self.graph = MiniGraph()

def add_node(self, nodeid):

self.graph.add_node (nodeid)

def add_edge(self, u, v, weight=None):

if not weight:

self.graph.add_edge (u, v, directed=True)

else:

self.graph.add_edge (u, v, data={'weight':weight}, directed=True)

def number_of_nodes(self):

return len(self.graph.nodes())

def number_of_edges(self):

return len(self.graph.edges())

def nodes(self):

return [id for id,_ in self.graph.nodes()]

def edges(self, u=None, data=False):

if (not u) and (not data):

return [(u,v) for u,v,_,_,_ in self.graph.edges()]

elif not u and data:

return [(u,v,d) for u,v,_,d,_ in self.graph.edges()]

elif u and not data:

return [(u1,v1) for u1,v1,_,d,_ in self.graph.edges() if u1==u]

else:

return [(u1,v1,d) for u1,v1,_,d,_ in self.graph.edges() if u1==u]

def in_edges(self, u, data=False):

if not data:

return [(u1,v1) for u1,v1,_,d,_ in self.graph.edges() if v1==u]

else:

return [(u1,v1,d) for u1,v1,_,d,_ in self.graph.edges() if v1==u]

def out_edges(self, u, data=False):

if not data:

return [(u1,v1) for u1,v1,_,d,_ in self.graph.edges() if u1==u]

else:

return [(u1,v1,d) for u1,v1,_,d,_ in self.graph.edges() if u1==u]

def neighbors(self, u):

return self.successors(u)

def successors(self, u):

return list(set([v1 for u1,v1,_,_,_ in self.graph.edges() if u1==u]))

def predecessors(self, v):

return list(set([u1 for u1,v1,_,_,_ in self.graph.edges() if v1==v]))

def in_degree(self, u):

return self.graph.in_degree(u)

def out_degree(self, u):

return self.graph.out_degree(u)

# ----------------------------------------------------------------- MiniGraph

import warnings

from collections import namedtuple, defaultdict

class MiniGraphError(Exception): pass

class MiniGraphWarning(Warning): pass

class MiniGraph(object):

__slots__ = ('_graph',)

def __init__(self, nodes=None, edges=None):

self._graph = {}

if nodes is None: nodes = {}

self.add_nodes(nodes)

if edges is None: edges = {}

self.add_edges(edges)

def add_node(self, nodeid, data=None):

if data is None:

data = {}

if nodeid in self._graph:

self._graph[nodeid][1].update(data)

else:

self._graph[nodeid] = (nodeid, data, {}, {})

def add_nodes(self, nodes):

for node in nodes:

try:

node, data = node

except TypeError:

data = {}

self.add_node(node, data=data)

def remove_node(self, nodeid):

g = self._graph

if nodeid not in g:

raise KeyError(nodeid)

_prune_edges(g, nodeid)

del g[nodeid]

def node(self, nodeid):

return self._graph[nodeid]

def nodes(self):

return [(nid, n[1]) for nid, n in self._graph.items()]

def add_edge(self, start, end, label=None, data=None, directed=True):

self.add_edges([(start, end, label, data, directed)])

#@profile

def add_edges(self, edges):

g = self._graph

add_edge = _add_edge

for edge in edges:

edgelen = len(edge)

if edgelen == 5:

start, end, label, data, directed = edge

elif edgelen == 2:

start, end = edge; label = data = None; directed = True

elif edgelen == 4:

start, end, label, data = edge; directed = True

elif edgelen == 3:

start, end, label = edge; data = None; directed = True

else:

raise MiniGraphError('Invalid edge: {}'.format(edge))

if data is None: data = {}

if start not in g: g[start] = (start, {}, {}, {})

if end not in g: g[end] = (end, {}, {}, {})

e = (start, end, label, data, directed)

#add_edge(g[start][2], label, end, e)

d = g[start][2]

if label not in d:

d[label] = innerdict = {}

else:

innerdict = d[label]

if end not in innerdict:

innerdict[end] = e

else:

if innerdict[end][4] != e[4]:

raise MiniGraphError(

'Cannot update directed and undirected edges.'

)

innerdict[end][3].update(e[3])

#add_edge(g[end][3], label, start, e)

d = g[end][3]

if label not in d:

d[label] = innerdict = {}

else:

innerdict = d[label]

if start not in innerdict:

innerdict[start] = e

else:

if innerdict[start][4] != e[4]:

raise MiniGraphError(

'Cannot update directed and undirected edges.'

)

innerdict[start][3].update(e[3])

if directed is False:

#add_edge(g[end][2], label, start, e)

d = g[end][2]

if label not in d:

d[label] = innerdict = {}

else:

innerdict = d[label]

if start not in innerdict:

innerdict[start] = e

else:

if innerdict[start][4] != e[4]:

raise MiniGraphError(

'Cannot update directed and undirected edges.'

)

innerdict[start][3].update(e[3])

#add_edge(g[start][3], label, end, e)

d = g[start][3]

if label not in d:

d[label] = innerdict = {}

else:

innerdict = d[label]

if end not in innerdict:

innerdict[end] = e

else:

if innerdict[end][4] != e[4]:

raise MiniGraphError(

'Cannot update directed and undirected edges.'

)

innerdict[end][3].update(e[3])

def remove_edge(self, start, end, label=None, directed=None):

g = self._graph

if start not in g: raise KeyError(start)

edges = g[start][2]

if label not in edges: raise KeyError(label)

if end not in edges[label]: raise KeyError(end)

_dir = g[start][2][label][end][4]

if directed is not None:

assert _dir == directed

try:

in_edges = g[end][3]

del edges[label][end]

if len(edges[label]) == 0:

del edges[label]

del in_edges[label][start]

if len(in_edges[label]) == 0:

del in_edges[label]

# undirected links are listed twice (except simple loops)

if not _dir and start != end:

edges = g[end][2]

in_edges = g[start][3]

del edges[label][start]

if len(edges[label]) == 0:

del edges[label]

del in_edges[label][end]

if len(in_edges[label]) == 0:

del in_edges[label]

except KeyError:

raise

warnings.warn(

'Unexpected KeyError while removing {} edge ({}, {}, {})'

.format('directed' if directed else 'undirected',

start, end, label),

MiniGraphWarning

)

def edge(self, start, end, label=None, directed=None):

e = self._graph[start][2][label][end]

if directed is not None:

assert e[4] == directed

return e

def edges(self):

return [e

for nid, n in self._graph.items()

for ed in n[2].values()

for e in ed.values()

# only include undirected links from the source node (whatever

# the source node was when it was instantiated)

if e[4] or e[0] == nid

]

def order(self):

return len(self._graph)

def size(self):

return len(self.edges())

def degree(self, nodeid):

n = self._graph[nodeid]

return (

sum(len(ed) for ed in n[2].values()) +

len([

e for ed in n[3].values() for e in ed.values()

# only count undirected edges here if they are simple loops

if e[4] or e[0] == e[1]

])

)

def out_degree(self, nodeid):

n = self._graph[nodeid]

return sum(len(ed) for ed in n[2].values())

# return (

#     sum(len(ed) for ed in n[2].values()) +

#     len([e  for ed in n[3].values()

#             for e in ed.values()

#             if e[4] == False and e[0] != e[1]])

# )

def in_degree(self, nodeid):

n = self._graph[nodeid]

return sum(len(ed) for ed in n[3].values())

# return (

#     sum(len(ed) for ed in n[3].values()) +

#     len([e  for ed in n[2].values()

#             for e in ed.values()

#             if e[4] == False and e[0] != e[1]])

# )

def subgraph(self, nodeids):

g = self._graph

nidset = set(nodeids)

return MiniGraph(

nodes=[(nid, g[nid][1]) for nid in nodeids],

edges=[e for start in nodeids

for label, ed in g[start][2].items()

for end, e in ed.items() if end in nidset]

)

# for a bit more speed, this can be inlined directly

def _add_edge(d, label, idx, e):

if label not in d:

d[label] = innerdict = {}

else:

innerdict = d[label]

if idx not in innerdict:

innerdict[idx] = e

else:

if innerdict[idx][4] != e[4]:

raise MiniGraphError(

'Cannot update directed and undirected edges.'

)

innerdict[idx][3].update(e[3])

הההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההה

XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
```

[VPL](http://vpl.dis.ulpgc.es/)
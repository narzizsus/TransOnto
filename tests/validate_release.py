"""Run with Python + RDFLib from repository root."""
from pathlib import Path
from rdflib import Graph, Namespace, RDF, OWL, URIRef
from rdflib.compare import isomorphic

T=Namespace("https://w3id.org/transonto#")
a=Graph().parse("ontology/transonto.ttl",format="turtle")
b=Graph().parse("ontology/transonto.owl",format="xml")
assert len(a)==len(b)==887 and isomorphic(a,b)
assert (URIRef("https://w3id.org/transonto"),OWL.versionIRI,URIRef("https://w3id.org/transonto/1.0")) in a
k=Graph().parse("kg/kg_all.ttl",format="turtle")
m=a+k
assert len(k)==12899 and len(m)==13651 and len(a&k)==135
union=Graph()
for lang,triples,entries,benchmarks in [('de',4109,180,175),('fr',2073,92,92),('en',6709,297,297)]:
    g=Graph().parse(f"kg/kg_{lang}.ttl",format="turtle")
    assert len(g)==triples
    assert len(set(g.subjects(RDF.type,T.LexicalEntry)))==entries
    assert len(set(g.subjects(RDF.type,T.BenchmarkItem)))==benchmarks
    union+=g
assert len(union)==12891 and len(union-k)==0 and len(k-union)==8
assert all(s==URIRef("https://w3id.org/transonto/kg/all") for s,p,o in k-union)
for cls,count in [(T.LexicalEntry,569),(T.ThaiForm,569),(T.BenchmarkItem,564),(T.GoldLabel,564),(T.Rule,12),(T.RuleAddition,14),(T.RuleAmbiguity,7),(T.ExpertDecision,11),(T.Expert,3),(T.EvaluationResult,1)]:
    assert len(set(k.subjects(RDF.type,cls)))==count
assert len(list(k.triples((None,T.hasGoldLabel,None))))==564
expected={'UC1_ambiguity.rq':5,'UC3_crl.rq':3,'UC4_explainability.rq':2,'UC5_coverage.rq':36,'UC6_errors.rq':40,'UC7_en_coverage.rq':12,'UC8_fr_additions.rq':14}
for p in sorted(Path("sparql").glob("*.rq")):
    r=list(m.query(p.read_text()))
    assert len(r)==expected[p.name], (p,len(r))
    if p.name=="UC3_crl.rq":
        assert {str(x[1]):(int(x[2]),int(x[3])) for x in r}=={'en':(3,35),'de':(4,35),'fr':(5,104)}
    print(p.name, len(r), "PASS (execution and row count)")
assert len(expected)==len(list(Path("sparql").glob("*.rq")))
print("PASS: RDF parse, ontology identity, isomorphism, union, ABox counts, seven query execution checks.")

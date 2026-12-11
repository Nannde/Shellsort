"""Bounded ALL-canonical-suffix cycle-price optimization on a fixed image.

Safe imports, no file writes. UNKNOWN has no candidate minimum. This
conditional optimum does not pay for acquiring the retained constraints.
"""
from fractions import Fraction
from scratch_root_anchored_rank_transfer import (
    build_anchored_rank_transfer, certify_cycle_price)


def canonical_suffix_optimum(generators, *, max_words=1000,
                             max_states=1000, max_window=4096,
                             max_total_cycle_work=25000000,
                             max_total_edge_work=20000000):
    for bound in (max_words,max_total_cycle_work,max_total_edge_work):
        if type(bound) is not int or bound<0:
            raise ValueError('Resource limits must be nonnegative integers')
    unknown=lambda why:dict(status='UNKNOWN',reason=why)
    base=build_anchored_rank_transfer(generators,(),max_states=max_states,
                                     max_window=max_window)
    if base['status']!='exact': return unknown(base['reason'])
    q=base['q']; ws=base['apery']; F=max(ws)-q+1
    holes=[g for g in range(1,max(1,F)) if g<ws[g%q]]
    extras=[g for g in holes if g!=1]
    if q==1:
        assert holes==[]
        word_count=1
    else:
        assert holes and holes[0]==1
        word_count=1;term=1
        for j in range(1,len(extras)+1):
            term*=len(extras)-j+1;word_count+=term
            if word_count>max_words: return unknown('canonical word count limit')
    if word_count>max_words: return unknown('canonical word count limit')
    V=len(base['states']); E=len(base['edges']); D=base['frontierWindow']
    if word_count*V*E>max_total_cycle_work:
        return unknown('total cycle work limit')
    rows=[];work=0
    def words(prefix,remaining):
        yield prefix+(1,)
        for i,g in enumerate(remaining):
            yield from words(prefix+(g,),remaining[:i]+remaining[i+1:])
    stream=[()] if q==1 else words((),tuple(extras))
    for word in stream:
        work+=max(1,len(word))*D*E
        if work>max_total_edge_work: return unknown('total edge work limit')
        graph=build_anchored_rank_transfer(generators,word,max_states=max_states,
                                          max_window=max_window)
        if graph['status']!='exact': return unknown(graph['reason'])
        cert=certify_cycle_price(graph)
        if cert['status']!='exact': return unknown(cert['reason'])
        rho=Fraction(cert['mean'])
        rows.append(dict(word=list(word),movePrice=str(rho),
                         comparisonPrice=str(rho+len(word)),certificate=cert))
    assert len(rows)==word_count
    move=min(Fraction(row['movePrice']) for row in rows)
    comparison=min(Fraction(row['comparisonPrice']) for row in rows)
    points=sorted({(Fraction(row['movePrice']),len(row['word'])) for row in rows})
    pareto=[]
    for rho,t in points:
        if any(r<=rho and u<=t and (r<rho or u<t) for r,u in points): continue
        pareto.append(dict(movePrice=str(rho),passes=t,
                           words=[row['word'] for row in rows
                                  if Fraction(row['movePrice'])==rho and len(row['word'])==t]))
    return dict(status='exact',generators=base['generators'],q=q,conductor=F,
                holes=holes,canonicalWordCount=word_count,
                states=V,edges=E,minimumMovePrice=str(move),
                minimumComparisonPrice=str(comparison),
                moveOptimalWords=[row['word'] for row in rows if Fraction(row['movePrice'])==move],
                comparisonOptimalWords=[row['word'] for row in rows if Fraction(row['comparisonPrice'])==comparison],
                pareto=pareto,rows=rows,
                scope='ALL suffix words on this fixed retained image; fixed-image asymptotic prices, no acquisition fee')

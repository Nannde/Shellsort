"""Exact shortest-distance updates when actual prefix gaps arrive.

Exploratory optimization of source generation; registered proofs unchanged.
"""
import heapq


class PrefixDistances:
    def __init__(self,d):
        self.d=d
        self.edges={}
        self.D=[None]*d
        self.D[0]=0

    def add(self,g):
        d=self.d;s=g%d;cost=(g-1)//d
        if not s or (s in self.edges and self.edges[s]<=cost):return
        self.edges[s]=cost
        heap=[]
        for a in range(d):
            old=self.D[(a+s)%d]
            if old is None:continue
            proposed=cost+old
            if self.D[a] is None or proposed<self.D[a]:
                self.D[a]=proposed;heapq.heappush(heap,(proposed,a))
        while heap:
            distance,a=heapq.heappop(heap)
            if self.D[a]!=distance:continue
            for s,cost in self.edges.items():
                b=(a-s)%d;proposed=distance+cost
                if self.D[b] is None or proposed<self.D[b]:
                    self.D[b]=proposed;heapq.heappush(heap,(proposed,b))

# huffman-cache
Huffman code as a caching algorithm

## Introduction

### Background
I accompanied my brother to the Cambridge undergraduate open day this week and sat in on a taster lecture about information theory. I found the idea of coding a given piece of information in a set using more or less "steps" depending on its likelihood interesting, and we were introduced to Huffman's algorithm, an efficient way of doing this. I wondered whether this could be used to cache data in a way that optimises both memory and time efficiency.

### Plan
Consider a large data store where some data is queried more than others. The database is subject to significant latency so caching is advisable, perhaps using an in-memory data structure. However, memory is limited: we can't possibly cache the entire dataset so we must consider what data should be cached at a given point in time. We could give each object in the cache a TTL, but what if we could use Huffman coding to rank what should be cached?
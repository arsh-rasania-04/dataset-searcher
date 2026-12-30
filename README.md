# C++17 BM25 review search

This terminal application reads the tenth field of the Amazon Fine Food Reviews CSV, filters stop words and HTML, and builds an in-memory inverted index. BM25 uses k1 = 1.5 and b = 0.75. It returns the top five documents by score, breaking ties by ascending internal ID. Only the first 10,000 indexed reviews have stored snippets.

## Run

Download [Amazon Fine Food Reviews](https://www.kaggle.com/datasets/snap/amazon-fine-food-reviews) and put Reviews.csv in data/ under the repository root. The archive excludes data and binaries. Use a C++17 compiler, Make and Python 3 for the benchmark.

    make run

Try green tea or dark chocolate. Type exit to quit. To measure indexing and query times, run

    make benchmark

## Benchmark

One run per version on a shared Linux environment, AMD EPYC 9V74, GCC 14.2, -O3, C++17. Both builds indexed 568,454 reviews from the same 300,904,694-byte CSV. The benchmark warms the index with 20 distinct queries then times five repeats of that set. The timer includes query tokenization, scoring and ranking, excluding terminal output. P95 uses nearest rank.

| Version | Index build | Median query | P95 query |
| --- | ---: | ---: | ---: |
| Original 5796fed | 15.02 s | 13.45 ms | 37.06 ms |
| Revised | 16.32 s | 9.47 ms | 23.11 ms |

Median query latency fell 29.5% using the unrounded readings of 13.4464 and 9.47465 ms. Indexing was slower in this run. Hardware, load and query mix affect timings. These results measure speed only.

To repeat the baseline from a checkout containing the original commit, run these commands after placing the CSV in data/. The original program exits only on the exit command, which the benchmark supplies.

    mkdir -p build/baseline
    git archive 5796fed include src | tar -x -C build/baseline
    c++ -std=c++17 -O3 -Ibuild/baseline/include build/baseline/src/*.cpp -o build/original
    python3 benchmark.py ./build/original

## Changes and limits

The ranker reads posting lists by const reference and uses partial_sort for the best five scores. For M matching documents, ranking costs O(M log k) for k >= 2, plus the cost of visiting postings. Hash lookup alone averages O(1) for a fixed-size key. The parser skips empty reviews, handles quoted commas and embedded newlines, and expects a header. IDs count indexed reviews, not CSV line numbers. The tokenizer targets English text and removes punctuation, so hyphenated words can merge. Per-document term counts must fit a signed 16-bit integer. No total memory saving or relevance metric was measured.

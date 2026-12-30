.PHONY: run build benchmark
CXXFLAGS = -std=c++17 -O3 -Iinclude
run: build
	./build/engine
build:
	mkdir -p build
	$(CXX) $(CXXFLAGS) src/*.cpp -o build/engine
benchmark: build
	python3 benchmark.py

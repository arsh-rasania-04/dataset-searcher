"""From the repository root, run make build then python3 benchmark.py."""
import re, subprocess, statistics, sys
queries = ['coffee','dog food','green tea','dark chocolate','gluten free','peanut butter','organic honey','cat treats','vanilla extract','milk','great taste','sugar','hot sauce','coconut oil','potato chips','decaf coffee','protein bar','almond milk','ginger tea','olive oil']
p=subprocess.run([sys.argv[1] if len(sys.argv)>1 else './build/engine'],input='\n'.join(queries*6+['exit','']),text=True,capture_output=True,check=True)
print(p.stdout.splitlines()[1])
times=[float(t) for t in re.findall(r'\(([0-9.e+-]+) ms\)',p.stdout)][20:]
assert len(times)==100 and 'No matching' not in p.stdout
print('100 warm queries, ms: median',statistics.median(times),'p95',sorted(times)[94])

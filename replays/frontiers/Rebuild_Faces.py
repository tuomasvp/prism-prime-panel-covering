"""Optional regeneration of the cached panel experiment. Requires g++ and OpenMP."""
from pathlib import Path
import tempfile
import os,subprocess
import csv,io,sys
def collect(stream,sink):
    for line in stream.splitlines():
        h,trials,b,single,g,w,pool=map(int,line.split())
        if b>=0 and g:
            assert b<96
            sink(h,trials,b,g)
def run():
    path=Path(__file__).resolve().parent
    o=io.StringIO()
    w=csv.writer(o,lineterminator='\n')
    w.writerow(['sample','h','panels','b','face_count'])
    with tempfile.TemporaryDirectory() as tmp:
        exe=Path(tmp)/'allfaces'
        if len(sys.argv)==1:
            subprocess.run(['g++','-O3','-march=native','-std=c++17','-fopenmp',
                            str(path/'allfaces.cpp'),'-o',str(exe)],check=True)
        for i in range(2):
            if len(sys.argv)==3:
                raw=Path(sys.argv[i+1]).read_text()
            else:
                assert len(sys.argv)==1
                env=os.environ.copy(); env.setdefault('OMP_NUM_THREADS','4')
                raw=subprocess.check_output([str(exe)]+(['fresh'] if i else []),env=env,text=True)
            collect(raw,lambda h,trials,b,g:w.writerow([i,h,trials,b,g]))
    assert o.getvalue().encode()==(path/'face_counts.csv').read_bytes()
    print('[PROVED] Both supplied histograms match the cached nonzero levels.')
if __name__=='__main__':
    if not __debug__: raise RuntimeError('Assertions must be enabled')
    run()

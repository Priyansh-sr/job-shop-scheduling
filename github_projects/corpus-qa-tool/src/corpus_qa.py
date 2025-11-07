import sys, os

def build_index(path):
    idx={}
    with open(path,'r') as f:
        for i,line in enumerate(f,1):
            for w in line.lower().strip().split():
                w=''.join(ch for ch in w if ch.isalnum())
                if not w: continue
                idx.setdefault(w,[]).append((i,line.strip()))
    return idx

if __name__=='__main__':
    if len(sys.argv)<3:
        print('usage: corpus_qa.py <file> <query>')
    else:
        idx=build_index(sys.argv[1])
        q=sys.argv[2].lower()
        print(idx.get(q,[]))

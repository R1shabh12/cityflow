import argparse,random
from collections import deque
from statistics import mean


def arrivals(steps,seed,north,east):
    rng=random.Random(seed)
    return [(rng.random()<north,rng.random()<east) for _ in range(steps)]


def simulate(events,adaptive=False,interval=5):
    if interval<1: raise ValueError('Interval must be positive')
    queues=[deque(),deque()]; waits=[]; lengths=[]; green=0; total=0
    for t,event in enumerate(events):
        for i,arrived in enumerate(event):
            if arrived: queues[i].append(t); total+=1
        if t%interval==0:
            if adaptive:
                if len(queues[0])!=len(queues[1]): green=0 if len(queues[0])>len(queues[1]) else 1
                else: green=1-green
            else: green=(t//interval)%2
        if queues[green]: waits.append(t-queues[green].popleft())
        lengths.append(sum(map(len,queues)))
    return {'arrived':total,'served':len(waits),'remaining':sum(map(len,queues)), 'mean_wait':mean(waits) if waits else 0,'mean_queue':mean(lengths) if lengths else 0,'max_queue':max(lengths,default=0)}


if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--steps',type=int,default=200); p.add_argument('--seed',type=int,default=7); p.add_argument('--north',type=float,default=.65); p.add_argument('--east',type=float,default=.25); args=p.parse_args()
    if args.steps<1 or not all(0<=v<=1 for v in (args.north,args.east)): p.error('Use positive steps and arrival probabilities between 0 and 1')
    events=arrivals(args.steps,args.seed,args.north,args.east)
    for label,adaptive in [('Fixed',False),('Adaptive',True)]:
        print(label)
        for key,value in simulate(events,adaptive).items(): print(f'  {key}: {value:.2f}' if isinstance(value,float) else f'  {key}: {value}')

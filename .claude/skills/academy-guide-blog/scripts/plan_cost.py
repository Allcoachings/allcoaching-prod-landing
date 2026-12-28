"""Yearly platform cost before 18% GST and gateway charges. Usage: python plan_cost.py <yearly fees in rupees> [ios]"""
import sys
def inr(n):
    s=str(int(round(n))); h,t=s[:-3],s[-3:]; o=""
    while len(h)>2: o=","+h[-2:]+o; h=h[:-2]
    return "₹"+((h+o+",") if h else "")+t
P=[("yearly Starter",6999,.10,0),("yearly Growth",12999,.075,1),("yearly Pro",24999,.05,1),("monthly Starter, 0%",3999*12,0,0),("monthly Growth, 0%",5999*12,0,1),("monthly Pro, 0%",7999*12,0,1)]
if __name__=="__main__":
    sys.stdout.reconfigure(encoding="utf8"); y=float(sys.argv[1]); ios="ios" in sys.argv
    r=sorted((b+y*f,n) for n,b,f,i in P if i or not ios); print("Fees",inr(y)); [print(inr(c),n) for c,n in r]

# NiteFly heel traced from the CME photo (2006 NiteFly V4, back view), image px -> front-view mm
# scale from rear screw spacing (38.1 mm) and neck back width (56 mm): 3.86 px/mm; origin: neck centre x, rear screw row y
S=3.86; X0=995; Y0=648
img_edge=[(844.2,647.6),(873,615.6),(889,574),(895.4,542),(908.2,510),(933.8,465.2),(965.8,426.8),(994.6,412.1),(1017,409.5),(1042.6,410.8),(1068.2,417.2),(1093.8,430),(1106.6,439.6),(1132.2,458.8),(1164.2,478),(1196.2,487.6),(1234.6,484.4),(1273,471.6),(1311.4,452.4)]
img_screws={"front bass":(1051,465),"front treble":(961,543),"rear treble":(924,648),"rear bass":(1071,648)}
def mm(p): return (-(p[0]-X0)/S, (Y0-p[1])/S)   # x (bass -), forward of rear row
EDGE=[mm(p) for p in img_edge]
SCREWS={k:mm(p) for k,p in img_screws.items()}
if __name__=="__main__":
    for p in EDGE: print([round(v,1) for v in p])
    for k,v in SCREWS.items(): print(k,[round(t,1) for t in v])

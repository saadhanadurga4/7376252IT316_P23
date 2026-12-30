import numpy as np

def number_plots(rows, cols):
    total=rows*cols
    nums=np.arange(1,total+1)
    return nums.reshape(rows,cols)
print(number_plots(2,3))

def corner_block(grid,k):
    return grid[-k:,-k:]
a = np.array([
    [10, 20, 30, 40],
    [50, 60, 70, 80],
    [90, 100, 110, 120]
])
print(corner_block(a,2))

def to_weeks(daily):
    weeks=(len(daily)//7)*7
    full=daily[:weeks]
    return full.reshape(weeks//7,7)
days = np.arange(1,22)
print(to_weeks(days))

def repair(a):
    result=a.copy()
    result[result<0]=a[a>=0].mean()
    return result 
readings = np.array([10, -1, 30, -1, 50])
print(repair(readings))

def dry_field(moisture,limit=30):
    average=moisture.mean(axis=1)
    result=np.where(average<limit)[0]
    return result
a = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])
print(dry_field(a))

def irrigation_days(moisture,limit=30):
    mask=moisture<limit
    result=mask.sum(axis=1)
    return result
a = np.array([
    [20, 35, 25],
    [40, 50, 60]
])
print(irrigation_days(a))

def broadcast_shape(a, b):
    a=list(a)
    b=list(b)
    while len(a)<len(b):
        a.insert(0, 1)
    while len(b)<len(a):
        b.insert(0,1)
    result=[]
    for x,y in zip(a,b):
        if x==y:
            result.append(x)
        elif x==1:
            result.append(y)
        elif y==1:
            result.append(x)
        else:
            return None
    return tuple(result)
print(broadcast_shape((2, 3), (3,)))


def calibrate(readings,error):
    result=readings-error[:,np.newaxis]
    return result
readings = np.array([
    [10, 20, 30],
    [40, 50, 60]
])
error = np.array([1, 2])
print(calibrate(readings,error))

def standardise(x):
    mean=x.mean(axis=0)
    std=x.std(axis=0)
    std[std==0]=1
    result=(x-mean)/std
    return result
x = np.array([
    [10, 20, 30],
    [20, 30, 40],
    [30, 40, 50]
])
print(standardise(x))

def to_gray(img):
    weights=np.array([0.299,0.587,0.114])
    gray=(img*weights).sum(axis=2)
    return np.round(gray).astype(np.uint8)
img = np.array([
    [[255, 0, 0], [0, 255, 0]],
    [[0, 0, 255], [255, 255, 255]]
], dtype=np.uint8)
print(to_gray(img))

def brighten(img,amount):
    new_img=img.astype(int)+amount
    result=np.clip(new_img,0,255)
    return result.astype(np.uint8)
img = np.array([
    [[100, 150, 200], [50, 100, 150]],
    [[200, 220, 240], [10, 20, 30]]
], dtype=np.uint8)
print(brighten(img, 50))

def centre_mirror(img,size):
    top=(img.shape[0]-size)//2
    left=(img.shape[1]-size)//2
    crop=img[top:top+size,left:left+size]
    return crop[:,::-1]
img = np.arange(1, 65).reshape(8, 8)
print(centre_mirror(img, 4))

def fast_distances(plants,pump):
    diff=plants-pump
    squared=diff**2
    total=squared.sum(axis=1)
    return np.sqrt(total)
plants = np.array([
    [1, 2],
    [3, 4],
    [5, 6],
    [7, 8]
])
pump = np.array([0, 0])
print(fast_distances(plants, pump))


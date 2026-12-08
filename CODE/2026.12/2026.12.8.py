import numpy as np




#信息熵  自己实现的
# pk=[8,2,3,4,5,6]
# b=0.0
# for i in pk:
#     a=(i/sum(pk))*np.log2(i/sum(pk))
#     b+=a
# Ent_D=-1*b
# print(Ent_D)




#信息熵 字典和数组的区别 看AI思路重写的
# def  entropy(labels):
#     if (len(labels)==0):
#         raise ValueError("没有样本")
#     counts={}
#     for label in labels:
#         counts[label]=counts.get(label,0)+1 #统计标签
#     re=0.0
#     for count in counts.values():
#         pk=count/len(labels)
#         re+=pk*np.log2(pk)
#     return re*-1

# print(f"{entropy([1, 1, 1, 0]):.4f}")




#信息增益的D_V
def entropy_v(labesl):
    D = [
        {"色泽": "青绿", "标签": "好瓜"},
        {"色泽": "乌黑", "标签": "好瓜"},
        {"色泽": "乌黑", "标签": "坏瓜"},
        {"色泽": "乌黑", "标签": "好瓜"},
        {"色泽": "浅白", "标签": "坏瓜"},
    ]
    D_v=[]
    for sampel in D:
        if sampel["色泽"]=="乌黑":
            D_v.append(sampel)

    counts={}
    for sample in D_v:
        label=sample["标签"]
        counts[label]=counts.get(label,0)+1
    re=0
    for count in counts.values():
        pk=count/len(D_v)
        re+=pk*np.log2(pk)
    return -re


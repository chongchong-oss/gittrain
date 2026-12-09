import numpy as np
from collections import Counter
from math import log2
from pprint import pprint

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
# def entropy_v(labesl):
#     D = [
#         {"色泽": "青绿", "标签": "好瓜"},
#         {"色泽": "乌黑", "标签": "好瓜"},
#         {"色泽": "乌黑", "标签": "坏瓜"},
#         {"色泽": "乌黑", "标签": "好瓜"},
#         {"色泽": "浅白", "标签": "坏瓜"},
#     ]
#     D_v=[]
#     for sampel in D:
#         if sampel["色泽"]=="乌黑":
#             D_v.append(sampel)

#     counts={}
#     for sample in D_v:
#         label=sample["标签"]
#         counts[label]=counts.get(label,0)+1
#     re=0
#     for count in counts.values():
#         pk=count/len(D_v)
#         re+=pk*np.log2(pk)
#     return -re




#决策树
FEATURES = ["纹理", "根蒂", "敲声"]
LABEL = "类别"
COLUMNS = FEATURES + [LABEL]
train_data = [
    ("清晰", "蜷缩", "浊响", "好瓜"),
    ("清晰", "蜷缩", "沉闷", "好瓜"),
    ("清晰", "稍蜷", "浊响", "好瓜"),
    ("清晰", "稍蜷", "沉闷", "好瓜"),
    ("清晰", "硬挺", "清脆", "坏瓜"),
    ("清晰", "硬挺", "浊响", "坏瓜"),
    ("稍糊", "蜷缩", "浊响", "好瓜"),
    ("稍糊", "稍蜷", "浊响", "好瓜"),
    ("稍糊", "硬挺", "浊响", "好瓜"),
    ("稍糊", "蜷缩", "沉闷", "坏瓜"),
    ("稍糊", "稍蜷", "清脆", "坏瓜"),
    ("稍糊", "硬挺", "清脆", "坏瓜"),
    ("模糊", "蜷缩", "沉闷", "坏瓜"),
    ("模糊", "蜷缩", "清脆", "坏瓜"),
    ("模糊", "稍蜷", "沉闷", "坏瓜"),
    ("模糊", "稍蜷", "浊响", "坏瓜"),
    ("模糊", "硬挺", "清脆", "坏瓜"),
    ("模糊", "硬挺", "浊响", "坏瓜"),
]

test_data = [
    ("清晰", "蜷缩", "清脆", "好瓜"),
    ("清晰", "硬挺", "沉闷", "坏瓜"),
    ("稍糊", "蜷缩", "清脆", "坏瓜"),
    ("稍糊", "稍蜷", "沉闷", "好瓜"),
    ("模糊", "硬挺", "沉闷", "坏瓜"),
    ("模糊", "稍蜷", "清脆", "坏瓜"),
]
def entropy(rows):#根据标签算熵
    counts=Counter(row[LABEL] for row in rows)
    result=0.0
    for count in counts.values:
        p=count/len(rows)
        result-=p*log2(p)
    return result

def split(rows,feature):#根据feature划分不同的组，feature可以是纹理，可以是根蒂，看传的ferature是什么
    groups={}
    for row in rows:
        value=rows[feature]
        if value not in groups:
            groups[value]=[]
        groups[value].append(row)
    return groups

def fit(rows,features):
    counts=Counter(row[LABEL]for row in rows)
    if len(counts)==1 or not features:
        return counts.most_common(1)[0][0]
    
if __name__=="__main__":
    train_rows=[dict(zip(COLUMNS,row))for row in train_data]
    tree=fit(train_rows,FEATURES)

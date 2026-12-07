

#rnakloss  AUC
positive=[0.9,0.6]
negative=[0.7,0.2]
loss=0
for p in positive:
    for n in negative:
        if p<n:
            loss+=1
        elif p==n:
            loss+=0.5
rank_loss=loss/(len(positive)+len(negative))
auc=1-rank_loss
print("rankloss:,AUC:",rank_loss,auc)


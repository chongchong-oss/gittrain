import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics import  roc_curve
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import r2_score

#rnakloss  AUC

# positive=[0.9,0.6]
# negative=[0.7,0.2]
# loss=0
# for p in positive:
#     for n in negative:
#         if p<n:
#             loss+=1
#         elif p==n:
#             loss+=0.5
# rank_loss=loss/(len(positive)+len(negative))
# auc=1-rank_loss
#print("rankloss:,AUC:",rank_loss,auc)




#实现一元线性方程
# def true_fun(x):
#     return 1.5*x+0.2
# np.random.seed(0)
# n_sample=30
# x_train=np.sort(np.random.rand(n_sample))
# noise=np.random.randn(n_sample)*0.05
# y_train=true_fun(x_train)+noise
# def fit(X,Y):
#     x_mean=np.mean(X)
#     y_mean=np.mean(Y)
#     numerator=np.sum(
#         (X-x_mean)*(Y-y_mean)
#     )
#     denominator=np.sum(
#         (X-x_mean)**2
#     )
#     w = numerator / denominator
#     b = y_mean - w * x_mean
#     return w, b
# def predict(X, w, b):
#     return w * X + b
# w, b = fit(x_train, y_train)
# y_pred = predict(x_train, w, b)
# def mse(y_true, y_pred):
#     return np.mean((y_true - y_pred) ** 2)
# loss = mse(y_train, y_pred)
# print("均方误差 MSE:", loss)





#实现多元线性方程
# X = np.array([
#     [1, 2, 3, 6],
#     [2, 5, 8, 7],
#     [8, 2, 6, 4],
# ])
# y=np.array([0.7,0.5,0.6])
# X=np.column_stack((X,np.ones(len(X))))
# def fit(X,y):
#     w=np.linalg.inv(X.T@X)@X.T@y
#     return w
# def predict(X,w):
#     return X@w
# w = fit(X, y)

# print("模型参数：", w)
# y_pred = predict(X, w)
# print("预测结果：", y_pred)









#使用一元线性回归模型

# def true_fun(X):
#     return 1.5 * X + 0.2
# np.random.seed(0)
# n_samples=100
# noise=0.05
# X=np.sort(np.random.rand(n_samples))
# y_true=true_fun(X)
# y = y_true + np.random.randn(n_samples) * noise
# X=X.reshape(-1,1)
# X_train, X_test, y_train, y_test = train_test_split(
#     X,
#     y,
#     test_size=0.2,
#     random_state=42
# )
# print("训练集形状：", X_train.shape)
# print("测试集形状：", X_test.shape)
# model = LinearRegression()
# model.fit(X_train, y_train)
# w = model.coef_[0]
# b = model.intercept_
# print("模型权重 w：", w)
# print("模型偏置 b：", b)
# y_train_pred = model.predict(X_train)
# y_test_pred = model.predict(X_test)
# mse = mean_squared_error(y_test, y_test_pred)
# mae = mean_absolute_error(y_test, y_test_pred)
# r2 = r2_score(y_test, y_test_pred)
# print("均方误差 MSE：", mse)
# print("平均绝对误差 MAE：", mae)
# print("决定系数 R2：", r2)



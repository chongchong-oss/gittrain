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
def true_fun(x):
    return 1.5*x+0.2
np.random.seed(0)
n_sample=30
x_train=np.sort(np.random.rand(n_sample))
noise=np.random.randn(n_sample)*0.05
y_train=true_fun(x_train)+noise
def fit(X,Y):
    x_mean=np.mean(X)
    y_mean=np.mean(Y)
    numerator=np.sum(
        (X-x_mean)*(Y-y_mean)
    )
    denominator=np.sum(
        (X-x_mean)**2
    )
    w = numerator / denominator
    b = y_mean - w * x_mean
    return w, b
def predict(X, w, b):
    return w * X + b
w, b = fit(x_train, y_train)
y_pred = predict(x_train, w, b)
def mse(y_true, y_pred):
    return np.mean((y_true - y_pred) ** 2)
loss = mse(y_train, y_pred)
print("均方误差 MSE:", loss)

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
# X_plot = np.linspace(0, 1, 100).reshape(-1, 1)
# y_plot_pred = model.predict(X_plot)
# y_plot_true = true_fun(X_plot)
# plt.figure(figsize=(10, 6))
# plt.scatter(
#     X_train, y_train,
#     color="blue",
#     label="Training Data"
# )
# plt.scatter(
#     X_test, y_test,
#     color="orange",
#     label="Testing Data"
# )
# plt.plot(
#     X_plot, y_plot_pred,
#     color="red",
#     linewidth=2,
#     label="Linear Regression"
# )
# plt.plot(
#     X_plot, y_plot_true,
#     color="green",
#     linestyle="--",
#     label="True Function"
# )
# plt.xlabel("X")
# plt.ylabel("Y")
# plt.title("Linear Regression Experiment")
# plt.legend()
# plt.grid()
# plt.show()
# residuals = y_test - y_test_pred
# plt.scatter(X_test, residuals)
# plt.axhline(y=0, color="red", linestyle="--")
# plt.xlabel("X")
# plt.ylabel("Residual")
# plt.title("Residual Analysis")
# plt.show()

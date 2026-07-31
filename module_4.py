# import pandas as pd
# from sklearn.model_selection import train_test_split
# from sklearn.linear_model import LinearRegression
# from sklearn.metrics import r2_score, mean_absolute_error

# # Load dataset
# df = pd.read_csv("sales.csv")

# # Convert categorical columns into numeric
# df = pd.get_dummies(df, columns=["Customer", "Product", "Category", "City"], drop_first=True)

# # Convert Date into numeric
# df["Date"] = pd.to_datetime(df["Date"])
# df["Date"] = df["Date"].map(pd.Timestamp.toordinal)

# # Features and Target
# X = df.drop(["OrderID", "TotalAmount"], axis=1)
# y = df["TotalAmount"]

# # Train-Test Split
# X_train, X_test, y_train, y_test = train_test_split(
#     X, y, test_size=0.2, random_state=42
# )

# # Train Linear Regression
# model = LinearRegression()
# model.fit(X_train, y_train)

# # Prediction
# y_pred = model.predict(X_test)

# # Evaluation
# print("R² Score:", r2_score(y_test, y_pred))
# print("MAE:", mean_absolute_error(y_test, y_pred))








# import pandas as pd
# from sklearn.model_selection import train_test_split
# from sklearn.linear_model import LinearRegression

# # Load dataset
# df = pd.read_csv("sales.csv")

# # Convert Date to numeric
# df["Date"] = pd.to_datetime(df["Date"])
# df["Date"] = df["Date"].map(pd.Timestamp.toordinal)

# # Convert categorical columns to numeric
# df = pd.get_dummies(df, columns=["Customer", "Product", "Category", "City"], drop_first=True)

# # Features and target
# X = df.drop(["OrderID", "TotalAmount"], axis=1)
# y = df["TotalAmount"]

# # Split the data
# X_train, X_test, y_train, y_test = train_test_split(
#     X, y, test_size=0.2, random_state=42
# )

# # Train Linear Regression model
# model = LinearRegression()
# model.fit(X_train, y_train)

# # Print coefficients
# coefficients = pd.DataFrame({
#     "Feature": X.columns,
#     "Coefficient": model.coef_
# })

# print("Model Coefficients:")
# print(coefficients)

# # Find the most important feature
# most_important = coefficients.loc[coefficients["Coefficient"].abs().idxmax()]

# print("\nMost Important Feature:")
# print("Feature:", most_important["Feature"])
# print("Coefficient:", most_important["Coefficient"])

# # Interpretation
# if most_important["Coefficient"] > 0:
#     print(f"\nInterpretation: '{most_important['Feature']}' has the strongest positive impact on TotalAmount.")
# else:
#     print(f"\nInterpretation: '{most_important['Feature']}' has the strongest negative impact on TotalAmount.")









# import pandas as pd
# from sklearn.model_selection import train_test_split
# from sklearn.linear_model import LinearRegression
# from sklearn.ensemble import RandomForestRegressor
# from sklearn.metrics import r2_score

# # Load dataset
# df = pd.read_csv("sales.csv")

# # Convert Date to numeric
# df["Date"] = pd.to_datetime(df["Date"])
# df["Date"] = df["Date"].map(pd.Timestamp.toordinal)

# # Convert categorical columns to numeric
# df = pd.get_dummies(df, columns=["Customer", "Product", "Category", "City"], drop_first=True)

# # Features and target
# X = df.drop(["OrderID", "TotalAmount"], axis=1)
# y = df["TotalAmount"]

# # Split the data
# X_train, X_test, y_train, y_test = train_test_split(
#     X, y, test_size=0.2, random_state=42
# )

# # Linear Regression
# lr = LinearRegression()
# lr.fit(X_train, y_train)
# lr_pred = lr.predict(X_test)
# lr_r2 = r2_score(y_test, lr_pred)

# # Random Forest Regressor
# rf = RandomForestRegressor(n_estimators=100, random_state=42)
# rf.fit(X_train, y_train)
# rf_pred = rf.predict(X_test)
# rf_r2 = r2_score(y_test, rf_pred)

# # Compare R² scores
# print("Linear Regression R² Score:", lr_r2)
# print("Random Forest R² Score:", rf_r2)

# if rf_r2 > lr_r2:
#     print("Yes, Random Forest improves the R² score on the test set.")
# elif rf_r2 < lr_r2:
#     print("No, Random Forest does not improve the R² score on the test set.")
# else:
#     print("Both models have the same R² score.")






# import pandas as pd
# from sklearn.model_selection import train_test_split
# from sklearn.linear_model import LogisticRegression
# from sklearn.metrics import classification_report

# # Load dataset
# df = pd.read_csv("sales.csv")

# # Create binary target
# df["HighPurchase"] = (df["TotalAmount"] > 10000).astype(int)

# # Convert Date to numeric
# df["Date"] = pd.to_datetime(df["Date"])
# df["Date"] = df["Date"].map(pd.Timestamp.toordinal)

# # Convert categorical columns
# df = pd.get_dummies(df, columns=["Customer", "Product", "Category", "City"], drop_first=True)

# # Features and target
# X = df.drop(["OrderID", "TotalAmount", "HighPurchase"], axis=1)
# y = df["HighPurchase"]

# # Split data
# X_train, X_test, y_train, y_test = train_test_split(
#     X, y, test_size=0.2, random_state=42
# )

# # Train Logistic Regression
# model = LogisticRegression(max_iter=1000)
# model.fit(X_train, y_train)

# # Predictions
# y_pred = model.predict(X_test)

# # Classification Report
# print(classification_report(y_test, y_pred))






# import pandas as pd
# import matplotlib.pyplot as plt
# from sklearn.model_selection import train_test_split
# from sklearn.linear_model import LogisticRegression
# from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay

# # Load dataset
# df = pd.read_csv("sales.csv")

# # Create binary target
# df["HighPurchase"] = (df["TotalAmount"] > 10000).astype(int)

# # Convert Date to numeric
# df["Date"] = pd.to_datetime(df["Date"])
# df["Date"] = df["Date"].map(pd.Timestamp.toordinal)

# # Convert categorical columns
# df = pd.get_dummies(df, columns=["Customer", "Product", "Category", "City"], drop_first=True)

# # Features and target
# X = df.drop(["OrderID", "TotalAmount", "HighPurchase"], axis=1)
# y = df["HighPurchase"]

# # Split data
# X_train, X_test, y_train, y_test = train_test_split(
#     X, y, test_size=0.2, random_state=42
# )

# # Train Logistic Regression
# model = LogisticRegression(max_iter=1000)
# model.fit(X_train, y_train)

# # Predictions
# y_pred = model.predict(X_test)

# # Confusion Matrix
# cm = confusion_matrix(y_test, y_pred)

# # Display Confusion Matrix
# disp = ConfusionMatrixDisplay(confusion_matrix=cm)
# disp.plot(cmap="Blues")
# plt.title("Confusion Matrix")
# plt.show()

# # Identify False Positives and False Negatives
# TN, FP, FN, TP = cm.ravel()

# print("True Negatives :", TN)
# print("False Positives:", FP)
# print("False Negatives:", FN)
# print("True Positives :", TP)







# import pandas as pd
# from sklearn.model_selection import train_test_split
# from sklearn.linear_model import LogisticRegression

# # Load dataset
# df = pd.read_csv("sales.csv")

# # Create binary target
# df["HighPurchase"] = (df["TotalAmount"] > 10000).astype(int)

# # Convert Date to numeric
# df["Date"] = pd.to_datetime(df["Date"])
# df["Date"] = df["Date"].map(pd.Timestamp.toordinal)

# # Convert categorical columns
# df = pd.get_dummies(df, columns=["Customer", "Product", "Category", "City"], drop_first=True)

# # Features and target
# X = df.drop(["OrderID", "TotalAmount", "HighPurchase"], axis=1)
# y = df["HighPurchase"]

# # Split data
# X_train, X_test, y_train, y_test = train_test_split(
#     X, y, test_size=0.2, random_state=42
# )

# # Train Logistic Regression
# model = LogisticRegression(max_iter=1000)
# model.fit(X_train, y_train)

# # Get probability of positive class (HighPurchase = 1)
# probabilities = model.predict_proba(X_test)[:, 1]

# # Create results DataFrame
# results = X_test.copy()
# results["Probability"] = probabilities

# # Display top 5 most confident positive predictions
# top5 = results.sort_values(by="Probability", ascending=False).head(5)

# print("Top 5 Samples Most Confident as Positive:")
# print(top5)








# import pandas as pd
# import matplotlib.pyplot as plt
# from sklearn.cluster import KMeans

# # Load dataset
# df = pd.read_csv("sales.csv")

# # Select two features
# X = df[["Quantity", "UnitPrice"]]

# # Plot for k = 3
# kmeans3 = KMeans(n_clusters=3, random_state=42)
# clusters3 = kmeans3.fit_predict(X)

# plt.figure(figsize=(6,5))
# plt.scatter(X["Quantity"], X["UnitPrice"], c=clusters3, cmap="viridis")
# plt.scatter(kmeans3.cluster_centers_[:,0],
#             kmeans3.cluster_centers_[:,1],
#             color="red", marker="X", s=200)
# plt.title("K-Means Clustering (k=3)")
# plt.xlabel("Quantity")
# plt.ylabel("UnitPrice")
# plt.show()

# # Plot for k = 5
# kmeans5 = KMeans(n_clusters=5, random_state=42)
# clusters5 = kmeans5.fit_predict(X)

# plt.figure(figsize=(6,5))
# plt.scatter(X["Quantity"], X["UnitPrice"], c=clusters5, cmap="rainbow")
# plt.scatter(kmeans5.cluster_centers_[:,0],
#             kmeans5.cluster_centers_[:,1],
#             color="black", marker="X", s=200)
# plt.title("K-Means Clustering (k=5)")
# plt.xlabel("Quantity")
# plt.ylabel("UnitPrice")
# plt.show()






# import pandas as pd
# import matplotlib.pyplot as plt
# from sklearn.cluster import KMeans

# # Load dataset
# df = pd.read_csv("sales.csv")

# # Select two features
# X = df[["Quantity", "UnitPrice"]]

# # Calculate inertia
# inertia = []

# for k in range(1, 11):
#     kmeans = KMeans(n_clusters=k, random_state=42)
#     kmeans.fit(X)
#     inertia.append(kmeans.inertia_)

# # Plot Elbow Curve
# plt.figure(figsize=(6,5))
# plt.plot(range(1,11), inertia, marker='o')
# plt.title("Elbow Method")
# plt.xlabel("Number of Clusters (k)")
# plt.ylabel("Inertia")
# plt.grid(True)
# plt.show()

# print("Choose the k where the curve starts to bend (the elbow).")







import pandas as pd
from sklearn.cluster import KMeans

# Load dataset
df = pd.read_csv("sales.csv")

# Select two features
X = df[["Quantity", "UnitPrice"]]

# Train K-Means (k = 3)
kmeans = KMeans(n_clusters=3, random_state=42)
df["Cluster"] = kmeans.fit_predict(X)

# Feature averages for each cluster
cluster_means = df.groupby("Cluster")[["Quantity", "UnitPrice"]].mean()

print("Cluster Feature Averages:")
print(cluster_means)

# Assign names
cluster_names = {}

for cluster in cluster_means.index:
    qty = cluster_means.loc[cluster, "Quantity"]
    price = cluster_means.loc[cluster, "UnitPrice"]

    if price > 20000:
        cluster_names[cluster] = "High Value Products"
    elif price > 5000:
        cluster_names[cluster] = "Medium Value Products"
    else:
        cluster_names[cluster] = "Low Value Products"

df["Cluster_Name"] = df["Cluster"].map(cluster_names)

print("\nCluster Names:")
print(df[["Product", "Quantity", "UnitPrice", "Cluster", "Cluster_Name"]])
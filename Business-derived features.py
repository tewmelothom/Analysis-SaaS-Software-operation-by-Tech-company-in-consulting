# 7.1 Date de référence (ici 2025-10-22)
current_date = pd.to_datetime("2025-10-22")

# 7.2 Months since start (durée de la relation)
df["months_since_start"] = ((current_date - df["start_date"]) / np.timedelta64(1, "m")).round(1)
df["months_since_start"] = df["months_since_start"].clip(lower=0)  # au cas où date future -> set à 0

# 7.3 Support intensity = tickets par mois (évite division par 0)
df["support_intensity"] = df.apply(
    lambda row: (row["total_tickets"] / row["months_since_start"]) if row["months_since_start"] > 0 else row["total_tickets"],
    axis=1
)

# 7.4 Usage score composite (pondération ex.)
df["usage_score"] = (
    df["avg_logins"] * 0.45 +
    df["avg_features"] * 0.35 +
    df["avg_reports"] * 0.20
)

# 7.5 Churn flag (inactif depuis > 3 mois)
# If last_active_month is NA -> consider inactive (ou choix métier : garder NA)
df["last_active_month"] = pd.to_datetime(df["last_active_month"])
df["months_inactive"] = ((current_date - df["last_active_month"]) / np.timedelta64(1, "m")).round(1)
# si last_active_month NaT -> on met une grande valeur (ex 999) pour indiquer inactivité
df["months_inactive"] = df["months_inactive"].fillna(999)
df["churn_flag"] = (df["months_inactive"] > 3).astype(int)

# 7.6 Revenue lost (moyenne mensuelle perdue par client churné)
revenue_lost_per_churn = df.loc[df["churn_flag"] == 1, "monthly_fee"].mean()

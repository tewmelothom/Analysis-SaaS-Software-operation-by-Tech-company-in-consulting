#2.1 Agrégation : calculer des moyennes d'usage par client
usage_agg = (
    usage_logs
    .groupby("client_id")
    .agg(
        avg_logins=("logins_count", "mean"),
        avg_reports=("reports_generated", "mean"),
        avg_features=("features_used", "mean"),
        avg_session_time=("avg_session_time", "mean"),
        last_active_month=("month", "max"), 
        months_recorded=("month", "nunique")  
    )
    .reset_index()
)

# 3.1 Agrégation du support par client
support_agg = (
    support_tickets
    .groupby("client_id")
    .agg(
        total_tickets=("ticket_id", "count"),      
        avg_satisfaction=("satisfaction_score", "mean"),  
        avg_response_time=("response_time_hours", "mean") 
    )
    .reset_index()
)

# 4.1 Calculer la fréquence de retards par client
billing_agg = (
    billing
    .groupby("client_id")
    .agg(
        months_billed=("month", "nunique"),        
        n_late_payments=("late_payment_flag", "sum"),  
        avg_late_payment=("late_payment_flag", "mean") 
    )
    .reset_index()
)

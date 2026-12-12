
from database import engine
from sqlalchemy import text

traffic_data = [
    ("192.168.1.10", "192.168.1.1", 54321, 80, "TCP", 120.5, "BENIGN", 0.98),
    ("192.168.1.15", "192.168.1.5", 44321, 443, "TCP", 85.2, "BENIGN", 0.96),
    ("10.0.0.25", "192.168.1.1", 5050, 80, "TCP", 250.8, "DDoS", 0.94),
    ("172.16.0.8", "192.168.1.10", 6000, 22, "TCP", 45.3, "PortScan", 0.91),
    ("192.168.1.20", "192.168.1.8", 50120, 53, "UDP", 32.1, "BENIGN", 0.99),
    ("10.0.0.30", "192.168.1.5", 8080, 443, "TCP", 310.4, "Bot", 0.89),
]

alert_data = [
    ("10.0.0.25", "192.168.1.1", "DDoS", "Critical", "Suspicious high-volume traffic detected."),
    ("172.16.0.8", "192.168.1.10", "PortScan", "High", "Multiple connection attempts detected."),
    ("10.0.0.30", "192.168.1.5", "Bot", "High", "Traffic classified as bot-related activity."),
]

with engine.begin() as connection:
    connection.execute(text("""
        INSERT INTO traffic_logs
        (source_ip, destination_ip, source_port, destination_port,
         protocol, flow_duration, prediction, confidence)
        VALUES
        (:src, :dst, :sport, :dport, :protocol, :duration, :prediction, :confidence)
    """), [
        {
            "src": row[0], "dst": row[1],
            "sport": row[2], "dport": row[3],
            "protocol": row[4], "duration": row[5],
            "prediction": row[6], "confidence": row[7]
        }
        for row in traffic_data
    ])

    connection.execute(text("""
        INSERT INTO security_alerts
        (source_ip, destination_ip, attack_type, severity, description)
        VALUES
        (:src, :dst, :attack, :severity, :description)
    """), [
        {
            "src": row[0], "dst": row[1],
            "attack": row[2], "severity": row[3],
            "description": row[4]
        }
        for row in alert_data
    ])

print("Demo data inserted successfully!")

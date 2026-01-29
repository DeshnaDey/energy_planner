export default function EnergyCard({ data }) {
    return (
        <div
            style={{
                marginTop: "1.5rem",
                padding: "1rem",
                border: "1px solid #ddd",
                borderRadius: "8px",
                maxWidth: "400px"
            }}
        >
            <h3>🏠 Rooftop Analysis</h3>
            <p>
                <strong>Prediction:</strong>{" "}
                {data.label === "solar_present" ? "Solar Detected" : "No Solar"}
            </p>
            <p>
                <strong>Confidence:</strong>{" "}
                {(data.confidence * 100).toFixed(2)}%
            </p>
        </div>
    );
}

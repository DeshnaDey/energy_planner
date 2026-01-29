import { useState } from "react";
import EnergyCard from "../components/EnergyCard";
import TradeTable from "../components/TradeTable";
import { predictSolar } from "../utils/api";

export default function Home() {
    const [result, setResult] = useState(null);
    const [loading, setLoading] = useState(false);

    const handleImageUpload = async (e) => {
        const file = e.target.files[0];
        if (!file) return;

        setLoading(true);
        try {
            const data = await predictSolar(file);
            setResult(data);
        } catch (err) {
            console.error(err);
            alert("Prediction failed");
        }
        setLoading(false);
    };

    return (
        <div style={{ padding: "2rem", fontFamily: "Arial" }}>
            <h1>⚡ Solar P2P Energy Planner</h1>

            <input type="file" accept="image/*" onChange={handleImageUpload} />

            {loading && <p>Running prediction...</p>}

            {result && <EnergyCard data={result} />}

            <TradeTable />
        </div>
    );
}

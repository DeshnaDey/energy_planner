export default function TradeTable() {
    const dummyTrades = [
        { id: 1, seller: "House A", buyer: "House B", units: 5 },
        { id: 2, seller: "House C", buyer: "House D", units: 3 }
    ];

    return (
        <div style={{ marginTop: "2rem" }}>
            <h3>🔁 P2P Energy Trades</h3>

            <table border="1" cellPadding="8">
                <thead>
                    <tr>
                        <th>Seller</th>
                        <th>Buyer</th>
                        <th>Units (kWh)</th>
                    </tr>
                </thead>
                <tbody>
                    {dummyTrades.map((trade) => (
                        <tr key={trade.id}>
                            <td>{trade.seller}</td>
                            <td>{trade.buyer}</td>
                            <td>{trade.units}</td>
                        </tr>
                    ))}
                </tbody>
            </table>
        </div>
    );
}

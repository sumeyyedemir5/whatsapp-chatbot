import { useEffect, useState } from "react";


export default function Assigned() {

    const [leads, setLeads] = useState([]);

    useEffect(() => {

        fetch("http://localhost:8000/api/sales/assigned")
            .then(res => res.json())
            .then(setLeads);

    }, []);


    return (
        <div style={{ padding: "20px" }}>

            <h2>🎯 Atanmış Müşteriler</h2>

            {leads.map((lead, index) => (
                <div key={index} style={{
                    border: "1px solid green",
                    padding: "10px",
                    marginBottom: "10px"
                }}>

                    <p>{lead.customer_name}</p>
                    <p>{lead.assigned_to}</p>

                </div>
            ))}

        </div>
    );
}
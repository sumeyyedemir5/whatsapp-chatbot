import useLeads from "../hooks/useLeads";


export default function Leads() {

    const leads = useLeads();

    return (
        <div style={{ padding: "20px" }}>

            <h2>📥 Bekleyen Müşteriler</h2>

            {leads.map((lead, index) => (
                <div key={index} style={{
                    border: "1px solid #ddd",
                    padding: "10px",
                    marginBottom: "10px",
                    borderRadius: "8px"
                }}>

                    <p><b>Ad:</b> {lead.customer_name}</p>
                    <p><b>Kurum:</b> {lead.company_name}</p>
                    <p><b>Telefon:</b> {lead.phone_number}</p>
                    <p><b>Sipariş:</b> {lead.order_detail}</p>

                </div>
            ))}

        </div>
    );
}
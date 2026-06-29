export async function getLeads() {
    const res = await fetch("http://localhost:8000/api/sales/leads");
    return res.json();
}
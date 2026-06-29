import { useEffect, useState } from "react";
import { getLeads } from "../api/sales";


export default function useLeads() {

    const [leads, setLeads] = useState([]);

    useEffect(() => {

        getLeads().then(data => {
            setLeads(data);
        });

    }, []);

    return leads;
}
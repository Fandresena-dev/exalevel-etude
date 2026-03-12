import http from "../../lib/axios";

export const ClientService = () => {
    const createClient = async (data: any) => {
        const response = await http.post("/clients", data);
        return response.data;
    };

    const updateClient = async (id: number, data: any) => {
        const response = await http.put(`/clients/${id}`, data);
        return response.data;
    };

    const getClients = async () => {
        const response = await http.get("/clients");
        return response.data;
    };

    const getClientById = async (id: string) => {
        const response = await http.get(`/clients/${id}`);
        return response.data;
    };
    return { createClient, updateClient, getClients, getClientById };
};

import http from "../../lib/axios";

export const LogService = () => {
    const getLogs = async () => {
        const response = await http.get("/logs");
        return response.data;
    };
    return { getLogs };
};

import http from "../../lib/axios";

export const LicenseService = () => {
    const updateLicenseDetail = async (client: string, data: any) => {
        const response = await http.post(
            `/licenses/detail/?client=${client}`,
            data,
        );
        return response.data;
    };

    const getLicenses = async () => {
        const response = await http.get("/licenses");
        return response.data;
    };

    const getLicenseByClient = async (client: string) => {
        const response = await http.get(`/licenses?client=${client}`);
        return response.data;
    };

    const getLicenseById = async (id: string) => {
        const response = await http.get(`/licenses/${id}`);
        return response.data;
    };
    return {
        updateLicenseDetail,
        getLicenses,
        getLicenseById,
        getLicenseByClient,
    };
};

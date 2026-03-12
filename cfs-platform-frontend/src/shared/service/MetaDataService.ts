import http from "../../lib/axios";

export const MetaDataService = () => {
    const getCountries = async () => {
        const response = await http.get("/billing-manual/countries");
        return response.data;
    };

    const getCategories = async () => {
        const response = await http.get("/billing-manual/categories");
        return response.data;
    };

    const getExistingCountry = async (countryCode?: string) => {
        const params = countryCode ? { country_code: countryCode } : {};
        const response = await http.get("/billing-manual/existing-countries", { params });
        return response.data;
    };

    const getExistingClientByCountry = async (countryCode: string) => {
        const response = await http.get(`/clients/country/${countryCode}`);
        return response.data;
    };

    return {
        getCountries,
        getCategories,
        getExistingCountry,
        getExistingClientByCountry,
    };
};

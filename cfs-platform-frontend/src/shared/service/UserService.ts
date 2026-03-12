import http from "../../lib/axios";

export const UserService = () => {
    const createUser = async (data: any) => {
        const response = await http.post("/users", data);
        return response.data;
    };

    const updateUser = async (id: number, data: any) => {
        const response = await http.put(`/users/${id}`, data);
        return response.data;
    };

    const getUsers = async () => {
        const response = await http.get("/users");
        return response.data;
    };

    const getUserById = async (userId: number) => {
        const response = await http.get(`/users/${userId}`);
        return response.data;
    };

    const checkLogin = async (data: any) => {
        try {
            const response = await http.post("/users/signin", data);
            return { status: response.status, data: response.data };
        } catch (error: any) {
            return { status: 401, data: error.response.data };
        }
    };

    const setPasswd = async (data: any, token?: string) => {
        try {
            const response = await http.post(
                "/users/passwd/?token=" + token,
                data,
            );
            return { status: response.status, data: response.data };
        } catch (error: any) {
            return { status: 401, data: error.response.data };
        }
    };

    const setSuPasswd = async (data: any) => {
        try {
            const response = await http.post("/users/passwdsu", data);
            return { status: response.status, data: response.data };
        } catch (error: any) {
            return { status: 401, data: error.response.data };
        }
    };
    return {
        createUser,
        updateUser,
        getUsers,
        checkLogin,
        setPasswd,
        setSuPasswd,
        getUserById,
    };
};

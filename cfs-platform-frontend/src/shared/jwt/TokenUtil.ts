import { jwtDecode } from "jwt-decode";

interface TokenPayload {
    user_id: string;
    email: string;
    exp: number;
}

export const getUserFromToken = (): TokenPayload | null => {
    const token = localStorage.getItem("token");
    if (!token) return null;

    try {
        const decoded = jwtDecode<TokenPayload>(token);
        return decoded;
    } catch (err) {
        console.error("Invalid token", err);
        return null;
    }
};

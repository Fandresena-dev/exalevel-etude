import { defineStore } from "pinia";
import { jwtDecode } from "jwt-decode";

export const useAuthStore = defineStore("auth", {
    state: () => ({
        user: null as null | { user_email: string; user_id: string },
    }),
    actions: {
        loadUserFromToken() {
            const token = localStorage.getItem("token");
            if (!token) return;

            try {
                const decoded = jwtDecode(token);
                this.user = {
                    email: decoded.email,
                    firstname: decoded.firstname,
                    lastname: decoded.lastname,
                    type: decoded.type,
                    id: decoded.id,
                };
            } catch (err) {
                console.error("Invalid token");
            }
        },
    },
});

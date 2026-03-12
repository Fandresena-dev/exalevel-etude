import dayjs from "dayjs";
import utc from "dayjs/plugin/utc";

dayjs.extend(utc);
export function useDate() {
    function formatDate(timestamp: any) {
        if (!timestamp) return "";
        return dayjs.utc(timestamp).local().format("DD/MM/YYYY HH:mm");
    }
    return { formatDate };
}

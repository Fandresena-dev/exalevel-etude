import http from "../../lib/axios";

export const DashboardService = () => {
    const getFeesSummary = async () => {
        const response = await http.get("/fee-analysis/fees/summary");
        return response.data;
    };

    const getPendingReviewCount = async () => {
        const response = await http.get(
            "/billing-invoice/reviews/pending-count",
        );
        return response.data.pending_count;
    };

    const getFeesTrend = async () => {
        const response = await http.get("/fee-analysis/dashboard/fees-trend");
        return response.data;
    };

    const getTop10Events = async () => {
        const response = await http.get("/fee-analysis/dashboard/top_10_events");
        return response.data;
    };

    return { 
        getFeesSummary, 
        getPendingReviewCount, 
        getFeesTrend,
        getTop10Events
    };
};

import http from "../../lib/axios";

export const BucketService = () => {
    // This is currently not called since uploading file will directly
    // create the corresponding file in t_file_upload
    const createBucket = async (data: any) => {
        const response = await http.post("/buckets", data);
        return response.data;
    };

    const getBuckets = async (rootPath?: string) => {
        const url = rootPath
            ? `/buckets/?path=${encodeURIComponent(rootPath)}`
            : `/buckets`;
        const response = await http.get(url);
        return response.data;
    };

    // This is currently not used, simpler to use Nio JS directly
    const uploadFile = async (file: File) => {
        const formData = new FormData();
        formData.append("file", file);
        const response = await http.post(`/buckets/upload`, formData);
        return response.data;
    };

    const downloadFile = async (id: number) => {
        const url = `/buckets/download?id=${id}`;

        const response = await http.get(url, {
            responseType: "blob",
        });

        // Get filename from response headers (optional, fallback to "download")
        const disposition = response.headers["content-disposition"];
        let fileName = "download";
        if (disposition && disposition.includes("filename=")) {
            fileName = disposition
                .split("filename=")[1]
                .replace(/['"]/g, "")
                .trim();
        }

        // Create a blob URL and trigger download
        const blob = new Blob([response.data]);
        const link = document.createElement("a");
        link.href = window.URL.createObjectURL(blob);
        link.setAttribute("download", fileName);
        document.body.appendChild(link);
        link.click();
        link.remove();
        window.URL.revokeObjectURL(link.href);
    };
    return { createBucket, getBuckets, uploadFile, downloadFile };
};

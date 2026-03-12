import http from "../../lib/axios";

export const InvoiceService = () => {
  const getInvoice = async () => {
    const response = await http.get("/billing-invoice/review-queue");
    return response.data;
  };

  const getInvoiceById = async (filters: any) => {
    const response = await http.get("/billing-invoice/review-queue", {
      params: filters,
    });
    return response.data;
  };

const getInvoicesByClient = async (
  clientName: string,
  params: Record<string, any> = {}
) => {
  const p: Record<string, any> = { ...params };
  if (p.status === "all") delete p.status;

  Object.keys(p).forEach((k) => {
    if (p[k] === "" || p[k] === null || p[k] === undefined) delete p[k];
  });

  const url = `/billing-invoice/invoice-by-client/${encodeURIComponent(clientName)}`;
  const { data } = await http.get(url, { params: p });
  return data; 
};


  const getInvoiceStatusCounts = async (clientName: string, countryCode: string) => {
    const res = await http.get(
      `/billing-invoice/invoice-status-counts/${clientName}/${countryCode}`
    );
    return res.data;
  };

  const resolveReviewQueue = async (invoiceLineId: number, reason: string) => {
    const res = await http.post(
      `/billing-invoice/review-queue/resolve/by-invoice/${invoiceLineId}`,
      null,
      { params: { reason } }
    );
    return res.data;
  };

  const getReviewByInvoiceLineId = async (invoiceLineId: number) => {
    const res = await http.get(
      `/billing-invoice/review-queue/by-invoice/${invoiceLineId}`
    );
    return res.data;
  };

  const getInvoiceSummary = async (params: Record<string, any> = {}) => {
    const response = await http.get("/billing-invoice/invoice-summary-filter", { params });
    return response.data;
  };

  const deleteInvoiceSummary = async (file_metadata_id: number) => {
  const response = await http.delete(`/billing-invoice/invoice-summary/${file_metadata_id}`);
  return response.data;
};

  return {
    getInvoice,
    getInvoiceById,
    getInvoicesByClient,
    getInvoiceStatusCounts,
    resolveReviewQueue,
    getReviewByInvoiceLineId,
    getInvoiceSummary,
    deleteInvoiceSummary
  };
};

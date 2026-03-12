import http from "../../lib/axios";

export const BillingManualService = () => {
  // ----------------------
  // Utils export CSV
  // ----------------------
  type ExportVariant = "all" | "complete" | "incomplete";

  const toUpper = (v: any) =>
    (typeof v === "string" ? v : v?.value)?.toUpperCase?.() ?? "";

  const timestamp = () => {
    const now = new Date();
    const pad = (n: number) => n.toString().padStart(2, "0");
    return `${now.getFullYear()}${pad(now.getMonth() + 1)}${pad(
      now.getDate()
    )}_${pad(now.getHours())}${pad(now.getMinutes())}${pad(now.getSeconds())}`;
  };

  const ENDPOINTS: Record<ExportVariant, string> = {
    all: "/billing-manual/export-both",       // ou "/billing-manual/export-all" si tu l'as
    complete: "/billing-manual/export-complete",
    incomplete: "/billing-manual/export-incomplete",
  };

  const FILENAME_PREFIX: Record<ExportVariant, string> = {
    all: "billing_manual_both",
    complete: "billing_manual_complete",
    incomplete: "billing_manual_incomplete",
  };

  const downloadBillingCsv = async (
    variant: ExportVariant,
    country: string | { value: string },
    scheme: string
  ) => {
    const countryCode = toUpper(country);
    if (!countryCode) {
      alert("Veuillez sélectionner un pays avant l’export.");
      return;
    }

    try {
      const response = await http.get(ENDPOINTS[variant], {
        params: { country: countryCode, scheme: scheme },
        responseType: "blob",
      });

      // Cas où l’API renvoie un JSON (ex: {message:"Aucune donnée..."})
      const ct = (response.headers?.["content-type"] || "").toLowerCase();
      if (ct.includes("application/json")) {
        const text = await response.data.text();
        try {
          const payload = JSON.parse(text);
          alert(payload?.message ?? "Pas de données à exporter.");
        } catch {
          alert("Pas de données à exporter.");
        }
        return;
      }

      const blob = new Blob([response.data], { type: "text/csv" });
      const url = window.URL.createObjectURL(blob);
      const name = `${FILENAME_PREFIX[variant]}_${countryCode}_${timestamp()}.csv`;

      const a = document.createElement("a");
      a.href = url;
      a.setAttribute("download", name);
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      setTimeout(() => URL.revokeObjectURL(url), 1000);
    } catch (error) {
      console.error("Erreur lors du téléchargement CSV :", error);
      alert("Le téléchargement a échoué. Veuillez réessayer.");
    }
  };

  // Back-compat : garde l’ancienne API
  const downloadMissingFieldsCSV = async (country: string | { value: string }) =>
    downloadBillingCsv("incomplete", country);

  // Petits helpers pratiques (optionnels)
  const downloadCompleteCSV = async (country: string | { value: string }) =>
    downloadBillingCsv("complete", country);
  const downloadAllCSV = async (country: string | { value: string }) =>
    downloadBillingCsv("all", country);

  // ----------------------
  // Autres services
  // ----------------------
  const getBillingManual = async () => {
    const response = await http.get("/billing-manual/filter");
    return response.data;
  };

  const getBillingManualByCountry = async (
    countryCode: any,
    status: "all" | "incomplete" | "completed" = "all",
    page = 1,
    page_size = 10,
    scheme: any
    ) => {
    const response = await http.get("/billing-manual/filter", {
      params: {
        country_code : countryCode,
        status,
        page,
        page_size,
        scheme,
      },
    });
    return response.data;
  };

  const getBillingManualCount = async () => {
    const response = await http.get("/billing-manual/count-event-id");
    return response.data;
  };
  const getBillingManualById = async (manualId: number, countryCode?: string) => {
    const { data } = await http.get("/billing-manual/filter", {
      params: {
        manual_id: manualId,     
        country_code: countryCode, 
        status: "all",
        page: 1,
        page_size: 1,             
      },
    });

  // dépile la réponse paginée
  const items = Array.isArray(data?.items) ? data.items : (Array.isArray(data) ? data : []);
  return items[0] ?? null;
};

  const getBillingManualByEventId = async (eventId: any, countryCode: any) => {
    const response = await http.get("/billing-manual/filter", {
      params: {event_id : eventId, country_code : countryCode},
    });
    return response.data;
  };

  const getBillingManualByFilter = async (filters: any) => {
    const response = await http.get("/billing-manual/filter", {
      params: filters,
    });
    return response.data;
  };

  const updateBillingManual = async (id: any, data: any) => {
    const response = await http.put(`/billing-manual/${id}`, data);
    return response.data;
  };

  const getMissingFields = async (country_code:string) => {
    const response = await http.get("/billing-manual/missing-fields", {
      params: {country_code}
    });
    return response.data;
  };

  const getBillingManualCountByCountry = async (countryCode: any, scheme: string) => {
    const response = await http.get("/billing-manual/event-counts", {
      params: { country_code: countryCode, scheme: scheme },
    });
    return response.data;
  };

  const getBillingManualUploadInfo = async () => {
    const response = await http.get("/billing-invoice/metadata");
    return response.data;
  };

  const extractMastercardBillingManual = async (data: any) => {
    const response = await http.post("/billing-manual/mastercard/extract", data);
    return response.data;
  };

  const extractVisaBillingManual = async (data: any) => {
    const response = await http.post("/billing-manual/visa/extract", data);
    return response.data;
  };

  const extractBillingInvoice = async (data: any) => {
    const response = await http.post("/billing-invoice/ingest", data);
    return response.data;
  };

  const crossVerifyBillingInvoice = async () => {
    const response = await http.post("/billing-invoice/cross-verify");
    return response.data;
  };

  return {
    // existants
    getBillingManual,
    getBillingManualByCountry,
    getBillingManualCount,
    getBillingManualById,
    getBillingManualByEventId,
    getBillingManualByFilter,
    updateBillingManual,
    getMissingFields,
    getBillingManualCountByCountry,
    getBillingManualUploadInfo,
    extractMastercardBillingManual,
    extractVisaBillingManual,
    extractBillingInvoice,
    crossVerifyBillingInvoice,

    // exports
    downloadBillingCsv,           // nouvelle API générique
    downloadMissingFieldsCSV,     // compat: incomplete
    downloadCompleteCSV,          // helper
    downloadAllCSV,               // helper
  };
};

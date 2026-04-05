// Reusable API helper with fetch and auth token handling.
const Api = (() => {
  const getToken = () => localStorage.getItem(window.APP_CONFIG.TOKEN_KEY);

  async function request(path, options = {}) {
    const headers = { "Content-Type": "application/json", ...(options.headers || {}) };
    const token = getToken();
    if (token) headers.Authorization = `Bearer ${token}`;

    const response = await fetch(`${window.APP_CONFIG.API_BASE_URL}${path}`, {
      ...options,
      headers,
    });

    if (!response.ok) {
      let error = "Request failed";
      try {
        const payload = await response.json();
        error = payload.error || error;
      } catch (e) {
        // Keep generic error fallback for non-JSON responses.
      }
      throw new Error(error);
    }

    const contentType = response.headers.get("content-type") || "";
    if (contentType.includes("text/csv")) return response.text();
    return response.json();
  }

  return {
    login: (payload) => request("/login", { method: "POST", body: JSON.stringify(payload) }),
    getProducts: (category = "") => request(`/products${category ? `?category=${encodeURIComponent(category)}` : ""}`),
    createProduct: (payload) => request("/products", { method: "POST", body: JSON.stringify(payload) }),
    updateProduct: (id, payload) => request(`/products/${id}`, { method: "PUT", body: JSON.stringify(payload) }),
    deleteProduct: (id) => request(`/products/${id}`, { method: "DELETE" }),
    getTransactions: () => request("/transactions"),
    createTransaction: (payload) => request("/transactions", { method: "POST", body: JSON.stringify(payload) }),
    getDashboard: () => request("/dashboard"),
    getPrediction: (id) => request(`/predict/${id}`),
    exportReport: () => request("/reports/export"),
  };
})();

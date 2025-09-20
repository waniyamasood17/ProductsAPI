// API Configuration
const API_BASE_URL = 'http://localhost:8000';

// API Client Class
class ProductsAPI {
    constructor() {
        this.baseURL = API_BASE_URL;
    }

    // Generic request method
    async request(endpoint, options = {}) {
        const url = `${this.baseURL}${endpoint}`;
        const config = {
            headers: {
                'Content-Type': 'application/json',
                ...options.headers
            },
            ...options
        };

        try {
            const response = await fetch(url, config);
            
            if (!response.ok) {
                const errorData = await response.json().catch(() => ({}));
                throw new Error(errorData.detail || `HTTP error! status: ${response.status}`);
            }

            // Handle 204 No Content responses
            if (response.status === 204) {
                return null;
            }

            return await response.json();
        } catch (error) {
            console.error('API Request failed:', error);
            throw error;
        }
    }

    // Product CRUD operations
    async getProducts(skip = 0, limit = 100) {
        return this.request(`/products?skip=${skip}&limit=${limit}`);
    }

    async getProduct(id) {
        return this.request(`/products/${id}`);
    }

    async createProduct(productData) {
        return this.request('/products', {
            method: 'POST',
            body: JSON.stringify(productData)
        });
    }

    async updateProduct(id, productData) {
        return this.request(`/products/${id}`, {
            method: 'PUT',
            body: JSON.stringify(productData)
        });
    }

    async deleteProduct(id) {
        return this.request(`/products/${id}`, {
            method: 'DELETE'
        });
    }

    // Search and filter operations
    async searchProducts(query) {
        return this.request(`/products/search/${encodeURIComponent(query)}`);
    }

    async getProductsByCategory(category) {
        return this.request(`/products/category/${encodeURIComponent(category)}`);
    }

    async getProductsInStock() {
        return this.request('/products/in-stock');
    }

    async getProductBySku(sku) {
        return this.request(`/products/sku/${encodeURIComponent(sku)}`);
    }

    // Health check
    async healthCheck() {
        return this.request('/health');
    }

    // Get API info
    async getApiInfo() {
        return this.request('/');
    }
}

// Create global API instance
window.productsAPI = new ProductsAPI();

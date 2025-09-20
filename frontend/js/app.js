// Main Application Logic
function productManager() {
    return {
        // State
        products: [],
        filteredProducts: [],
        categories: [],
        totalProducts: 0,
        loading: false,
        isModalOpen: false,
        isEditMode: false,
        showToast: false,
        toastMessage: '',
        toastType: 'success',
        
        // Search and filter state
        searchQuery: '',
        selectedCategory: '',
        stockFilter: '',
        
        // Current product for editing
        currentProduct: {
            name: '',
            description: '',
            price: 0,
            currency: 'USD',
            category: '',
            brand: '',
            sku: '',
            quantity: 0
        },

        // Initialize the application
        async init() {
            await this.loadProducts();
            this.extractCategories();
        },

        // Load all products
        async loadProducts() {
            this.loading = true;
            try {
                this.products = await productsAPI.getProducts();
                this.filteredProducts = [...this.products];
                this.totalProducts = this.products.length;
                this.extractCategories();
            } catch (error) {
                this.showToastMessage('Failed to load products: ' + error.message, 'error');
            } finally {
                this.loading = false;
            }
        },

        // Extract unique categories from products
        extractCategories() {
            const categorySet = new Set();
            this.products.forEach(product => {
                if (product.category) {
                    categorySet.add(product.category);
                }
            });
            this.categories = Array.from(categorySet).sort();
        },

        // Search products
        async searchProducts() {
            if (!this.searchQuery.trim()) {
                this.applyFilters();
                return;
            }

            this.loading = true;
            try {
                const searchResults = await productsAPI.searchProducts(this.searchQuery);
                this.filteredProducts = searchResults;
                this.applyAdditionalFilters();
            } catch (error) {
                this.showToastMessage('Search failed: ' + error.message, 'error');
            } finally {
                this.loading = false;
            }
        },

        // Filter by category
        filterByCategory() {
            this.applyFilters();
        },

        // Filter by stock status
        filterByStock() {
            this.applyFilters();
        },

        // Apply all filters
        applyFilters() {
            let filtered = [...this.products];

            // Apply category filter
            if (this.selectedCategory) {
                filtered = filtered.filter(product => 
                    product.category === this.selectedCategory
                );
            }

            // Apply stock filter
            if (this.stockFilter === 'in-stock') {
                filtered = filtered.filter(product => product.in_stock);
            } else if (this.stockFilter === 'out-of-stock') {
                filtered = filtered.filter(product => !product.in_stock);
            }

            this.filteredProducts = filtered;
        },

        // Apply additional filters after search
        applyAdditionalFilters() {
            let filtered = [...this.filteredProducts];

            // Apply category filter
            if (this.selectedCategory) {
                filtered = filtered.filter(product => 
                    product.category === this.selectedCategory
                );
            }

            // Apply stock filter
            if (this.stockFilter === 'in-stock') {
                filtered = filtered.filter(product => product.in_stock);
            } else if (this.stockFilter === 'out-of-stock') {
                filtered = filtered.filter(product => !product.in_stock);
            }

            this.filteredProducts = filtered;
        },

        // Open add modal
        openAddModal() {
            this.isEditMode = false;
            this.currentProduct = {
                name: '',
                description: '',
                price: 0,
                currency: 'USD',
                category: '',
                brand: '',
                sku: '',
                quantity: 0
            };
            this.isModalOpen = true;
        },

        // Edit product
        editProduct(product) {
            this.isEditMode = true;
            this.currentProduct = {
                id: product.id,
                name: product.name,
                description: product.description || '',
                price: product.price,
                currency: product.currency,
                category: product.category || '',
                brand: product.brand || '',
                sku: product.sku || '',
                quantity: product.quantity
            };
            this.isModalOpen = true;
        },

        // Delete product
        async deleteProduct(productId) {
            if (!confirm('Are you sure you want to delete this product?')) {
                return;
            }

            this.loading = true;
            try {
                await productsAPI.deleteProduct(productId);
                this.showToastMessage('Product deleted successfully', 'success');
                await this.loadProducts();
                this.applyFilters();
            } catch (error) {
                this.showToastMessage('Failed to delete product: ' + error.message, 'error');
            } finally {
                this.loading = false;
            }
        },

        // Save product (create or update)
        async saveProduct() {
            this.loading = true;
            try {
                const productData = {
                    name: this.currentProduct.name,
                    description: this.currentProduct.description,
                    price: parseFloat(this.currentProduct.price),
                    currency: this.currentProduct.currency,
                    category: this.currentProduct.category,
                    brand: this.currentProduct.brand,
                    sku: this.currentProduct.sku,
                    quantity: parseInt(this.currentProduct.quantity) || 0
                };

                if (this.isEditMode) {
                    await productsAPI.updateProduct(this.currentProduct.id, productData);
                    this.showToastMessage('Product updated successfully', 'success');
                } else {
                    await productsAPI.createProduct(productData);
                    this.showToastMessage('Product created successfully', 'success');
                }

                this.closeModal();
                await this.loadProducts();
                this.applyFilters();
            } catch (error) {
                this.showToastMessage('Failed to save product: ' + error.message, 'error');
            } finally {
                this.loading = false;
            }
        },

        // Close modal and reset form
        closeModal() {
            this.isModalOpen = false;
            this.isEditMode = false;
            this.currentProduct = {
                name: '',
                description: '',
                price: 0,
                currency: 'USD',
                category: '',
                brand: '',
                sku: '',
                quantity: 0
            };
        },

        // Show toast message
        showToastMessage(message, type = 'success') {
            this.toastMessage = message;
            this.toastType = type;
            this.showToast = true;
            
            // Auto-hide toast after 3 seconds
            setTimeout(() => {
                this.showToast = false;
            }, 3000);
        },

        // Format currency
        formatCurrency(amount, currency = 'USD') {
            return new Intl.NumberFormat('en-US', {
                style: 'currency',
                currency: currency
            }).format(amount);
        },

        // Format date
        formatDate(dateString) {
            return new Date(dateString).toLocaleDateString('en-US', {
                year: 'numeric',
                month: 'short',
                day: 'numeric',
                hour: '2-digit',
                minute: '2-digit'
            });
        }
    };
}

// Global error handler
window.addEventListener('error', function(e) {
    console.error('Global error:', e.error);
});

// Handle unhandled promise rejections
window.addEventListener('unhandledrejection', function(e) {
    console.error('Unhandled promise rejection:', e.reason);
});

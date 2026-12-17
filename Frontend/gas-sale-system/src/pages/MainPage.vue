<template>
  <div class="page">
    <!-- ================= HEADER ================= -->
    <header class="header">
      <div>
        <p class="welcome">WELCOME BACK 👋</p>
        <h1>Gas Sale System</h1>
        <p class="subtitle">
          Manage today's gas sales and transactions
        </p>
      </div>

      <div class="date-box">
        <span>📅</span>
        <div>
          <small>Today</small>
          <strong>{{ currentDate }}</strong>
        </div>
      </div>
    </header>

    <!-- ================= DATE SEARCH ================= -->
    <section class="search-card">
      <form @submit.prevent="handleCheckSale">
        <div class="date-field">
          <label>Start Date</label>
          <input type="date" v-model="startDate" required />
        </div>

        <div class="date-field">
          <label>End Date</label>
          <input type="date" v-model="endDate" required />
        </div>

        <button type="submit" class="check-sale-btn" :disabled="searchLoading">
          <span v-if="searchLoading">Searching...</span>
          <span v-else>🔍 Check Sale</span>
        </button>
      </form>
    </section>

    <!-- ================= SEARCH RESULTS ================= -->
    <section class="stats-grid">
      <!-- Total Sale -->
      <div class="stat-card sale-card">
        <div class="stat-icon">💰</div>
        <div>
          <p>Total Sale</p>
          <h2>Rs. {{ formatNumber(total_sale) }}</h2>
          <span>Selected date range</span>
        </div>
      </div>

      <!-- Total Gas -->
      <div class="stat-card kg-card">
        <div class="stat-icon">⚖️</div>
        <div>
          <p>Total Gas</p>
          <h2>{{ formatNumber(total_killo) }} Kg</h2>
          <span>Gas sold</span>
        </div>
      </div>

      <!-- Total Paid -->
      <div class="stat-card paid-card">
        <div class="stat-icon">💵</div>
        <div>
          <p>Total Paid</p>
          <h2>Rs. {{ formatNumber(total_payment) }}</h2>
          <span>Payments received</span>
        </div>
      </div>

      <!-- Pending -->
      <div class="stat-card pending-card">
        <div class="stat-icon">⏳</div>
        <div>
          <p>Pending</p>
          <h2>Rs. {{ formatNumber(total_pendings) }}</h2>
          <span>Outstanding amount</span>
        </div>
      </div>
    </section>

    <!-- ================= MAIN CONTENT ================= -->
    <section class="content-grid">
      <!-- ================= NEW TRANSACTION ================= -->
      <div class="form-card">
        <div class="card-header">
          <div>
            <h2>➕ New Transaction</h2>
            <p>Add a new gas sale transaction</p>
          </div>
        </div>

        <form @submit.prevent="handleCreateTrans">
          <div class="form-grid">
            <!-- Sale Price -->
            <div class="form-group">
              <label>Sale Price / Kg</label>
              <div class="input-wrapper">
                <span>Rs.</span>
                <input
                  type="number"
                  v-model.number="gasSalePrice"
                  placeholder="Enter sale price"
                  min="0"
                  step="0.01"
                  required
                />
              </div>
            </div>

            <!-- Transaction Amount -->
            <div class="form-group">
              <label>Transaction Amount</label>
              <div class="input-wrapper">
                <span>Rs.</span>
                <input
                  type="number"
                  v-model.number="transAmount"
                  placeholder="Enter transaction amount"
                  min="0"
                  step="0.01"
                  required
                />
              </div>
            </div>

            <!-- Gas Quantity -->
            <div class="form-group">
              <label>Gas Quantity</label>
              <div class="input-wrapper">
                <span>⚖</span>
                <input
                  type="number"
                  v-model.number="gasKG"
                  placeholder="Enter gas in Kg"
                  min="0"
                  step="0.01"
                  required
                />
                <span class="unit">Kg</span>
              </div>
            </div>

            <!-- Paid -->
            <div class="form-group">
              <label>Paid Amount</label>
              <div class="input-wrapper">
                <span>Rs.</span>
                <input
                  type="number"
                  v-model.number="paid"
                  placeholder="Enter paid amount"
                  min="0"
                  step="0.01"
                  required
                />
              </div>
            </div>

            <!-- Customer -->
            <div class="form-group full-width">
              <label>Customer Name</label>
              <div class="input-wrapper">
                <span>👤</span>
                <input
                  type="text"
                  v-model="customer"
                  placeholder="Enter customer name"
                />
              </div>
            </div>
          </div>

          <!-- ================= TRANSACTION PREVIEW ================= -->
          <div v-if="gasKG || transAmount || paid" class="transaction-preview">
            <div>
              <span>Gas</span>
              <strong>{{ gasKG || 0 }} Kg</strong>
            </div>
            <div>
              <span>Amount</span>
              <strong>Rs. {{ formatNumber(transAmount || 0) }}</strong>
            </div>
            <div>
              <span>Paid</span>
              <strong>Rs. {{ formatNumber(paid || 0) }}</strong>
            </div>
            <div>
              <span>Pending</span>
              <strong class="preview-pending">
                Rs.
                {{
                  formatNumber(
                    Math.max((transAmount || 0) - (paid || 0), 0)
                  )
                }}
              </strong>
            </div>
          </div>

          <!-- Error -->
          <p v-if="errorMessage" class="error-msg">⚠️ {{ errorMessage }}</p>

          <!-- Success -->
          <p v-if="successMessage" class="success-msg">✓ {{ successMessage }}</p>

          <!-- Add Transaction -->
          <button type="submit" class="add-trans" :disabled="transactionLoading">
            <span v-if="transactionLoading">Adding Transaction...</span>
            <span v-else>➕ Add Transaction</span>
          </button>
        </form>
      </div>

      <!-- ================= TODAY OVERVIEW ================= -->
      <div class="side-card">
        <div class="side-icon">📊</div>
        <h2>Today's Overview</h2>
        <p class="side-description">
          Keep track of your gas sales, received payments, and outstanding
          customer balances.
        </p>

        <!-- Revenue -->
        <div class="overview-item">
          <div>
            <span class="overview-icon">💰</span>
            <span>Total Revenue</span>
          </div>
          <strong>Rs. {{ formatNumber(total_daily_sale) }}</strong>
        </div>

        <!-- Gas -->
        <div class="overview-item">
          <div>
            <span class="overview-icon">⚖️</span>
            <span>Gas Sold</span>
          </div>
          <strong>{{ formatNumber(total_daily_killo) }} Kg</strong>
        </div>

        <!-- Collected -->
        <div class="overview-item">
          <div>
            <span class="overview-icon">💵</span>
            <span>Collected</span>
          </div>
          <strong>Rs. {{ formatNumber(total_daily_payment) }}</strong>
        </div>

        <!-- Outstanding -->
        <div class="overview-item">
          <div>
            <span class="overview-icon">⏳</span>
            <span>Outstanding</span>
          </div>
          <strong class="outstanding">
            Rs. {{ formatNumber(total_daily_pendings) }}
          </strong>
        </div>

        <!-- Refresh -->
        <button type="button" class="refresh-btn" @click="getTotalSale">
          🔄 Refresh Dashboard
        </button>
      </div>
    </section>
  </div>
</template>

<script>
export default {
  data() {
    return {
      gasSalePrice: null,
      transAmount: null,
      gasKG: null,
      paid: null,
      customer: "",

      startDate: "",
      endDate: "",

      errorMessage: "",
      successMessage: "",

      transactionLoading: false,
      searchLoading: false,

      total_daily_sale: 0,
      total_daily_killo: 0,
      total_daily_payment: 0,
      total_daily_pendings: 0,

      total_sale: 0,
      total_killo: 0,
      total_payment: 0,
      total_pendings: 0,
    };
  },
  computed: {
    currentDate() {
      return new Date().toLocaleDateString("en-PK", {
        day: "2-digit",
        month: "short",
        year: "numeric",
      });
    },
  },
  mounted() {
    this.getTotalSale();
  },
  methods: {
    async handleCheckSale() {
      this.errorMessage = "";
      this.successMessage = "";
      this.searchLoading = true;

      try {
        if (!this.startDate || !this.endDate) {
          throw new Error("Please select both start date and end date.");
        }

        if (this.startDate > this.endDate) {
          throw new Error("Start date cannot be after end date.");
        }

        const url = `http://127.0.0.1:8000/api/get_sale_by_date/?start_date=${this.startDate}&end_date=${this.endDate}`;
        console.log("Request URL:", url);

        const response = await fetch(url, {
          method: "GET",
        });
        console.log("Status:", response.status);

        const data = await response.json();
        console.log("Date range response:", data);

        if (!response.ok) {
          throw new Error(data.message || "Unable to get sale data.");
        }

        this.total_sale = data.total_sale || 0;
        this.total_killo = data.total_sale_kg || 0;
        this.total_payment = data.total_pay || 0;
        this.total_pendings = data.total_pending_amount || 0;
      } catch (error) {
        console.error(error);
        this.errorMessage = error.message || "Something went wrong.";
      } finally {
        this.searchLoading = false;
      }
    },

    async handleCreateTrans() {
      this.errorMessage = "";
      this.successMessage = "";
      this.transactionLoading = true;

      try {
        const response = await fetch(
          "http://127.0.0.1:8000/api/create_transaction/",
          {
            method: "POST",
            headers: {
              "Content-Type": "application/json",
            },
            body: JSON.stringify({
              price_kg:
                this.gasSalePrice === null ? null : Number(this.gasSalePrice),
              trans_amount:
                this.transAmount === null ? null : Number(this.transAmount),
              sale_kg: this.gasKG === null ? null : Number(this.gasKG),
              paid: this.paid === null ? null : Number(this.paid),
              customer:
                this.customer.trim() === "" ? null : this.customer.trim(),
            }),
          }
        );

        const data = await response.json();
        console.log(data);

        if (!response.ok) {
          throw new Error(data.message || "Unable to create transaction.");
        }

        this.successMessage = "Transaction added successfully!";
        await this.getTotalSale();

        this.gasSalePrice = null;
        this.transAmount = null;
        this.gasKG = null;
        this.paid = null;
        this.customer = "";
      } catch (error) {
        console.error(error);
        this.errorMessage = error.message || "Something went wrong.";
      } finally {
        this.transactionLoading = false;
      }
    },

    async getTotalSale() {
      try {
        const res = await fetch(
          "http://127.0.0.1:8000/api/get_daily_sale/",
          {
            method: "GET",
            headers: {
              "Content-Type": "application/json",
            },
          }
        );

        const data = await res.json();
        console.log("Today's sale:", data);

        if (!res.ok) {
          throw new Error("Unable to load dashboard.");
        }

        this.total_daily_sale = data.total_sale_today || 0;
        this.total_daily_killo = data.total_sale_kg_today || 0;
        this.total_daily_payment = data.total_pay_today || 0;
        this.total_daily_pendings = data.total_pending_amount_today || 0;
      } catch (error) {
        console.error(error);
        this.errorMessage = "Unable to load today's dashboard data.";
      }
    },

    formatNumber(value) {
      return Number(value || 0).toLocaleString("en-PK", {
        maximumFractionDigits: 2,
      });
    },
  },
};
</script>

<style scoped>
*,
*::before,
*::after {
  box-sizing: border-box;
}

.page {
  min-height: 100vh;
  padding: 35px;
  background: #f5f7fb;
  font-family: Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
  color: #1f2937;
}

.header {
  max-width: 1250px;
  margin: 0 auto 25px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 20px;
}

.welcome {
  margin: 0 0 5px;
  font-size: 12px;
  font-weight: 700;
  color: #6b7280;
  letter-spacing: 1.5px;
}

.header h1 {
  margin: 0;
  font-size: 32px;
  font-weight: 800;
  color: #111827;
}

.subtitle {
  margin: 7px 0 0;
  color: #6b7280;
  font-size: 14px;
}

.date-box {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 13px 18px;
  background: white;
  border: 1px solid #e5e7eb;
  border-radius: 14px;
  box-shadow: 0 5px 20px rgba(0, 0, 0, 0.04);
}

.date-box > span {
  font-size: 23px;
}

.date-box small {
  display: block;
  color: #9ca3af;
  font-size: 11px;
}

.date-box strong {
  display: block;
  margin-top: 2px;
  font-size: 14px;
}

.search-card {
  max-width: 1250px;
  margin: 0 auto 20px;
  padding: 20px;
  background: white;
  border: 1px solid #e8ebf0;
  border-radius: 18px;
  box-shadow: 0 8px 25px rgba(15, 23, 42, 0.05);
}

.search-card form {
  display: grid;
  grid-template-columns: 1fr 1fr 180px;
  gap: 15px;
  align-items: end;
}

.date-field {
  display: flex;
  flex-direction: column;
}

.date-field label {
  margin-bottom: 7px;
  font-size: 13px;
  font-weight: 700;
  color: #374151;
}

.date-field input {
  width: 100%;
  height: 48px;
  padding: 0 12px;
  border: 1.5px solid #e5e7eb;
  border-radius: 11px;
  background: #fafbfc;
  color: #111827;
  outline: none;
  font-size: 14px;
  cursor: pointer;
}

.date-field input:focus {
  background: white;
  border-color: #2563eb;
  box-shadow: 0 0 0 4px rgba(37, 99, 235, 0.09);
}

.check-sale-btn {
  height: 48px;
  border: none;
  border-radius: 11px;
  background: #2563eb;
  color: white;
  font-size: 14px;
  font-weight: 700;
  cursor: pointer;
  transition: 0.2s;
}

.check-sale-btn:hover {
  background: #1d4ed8;
  transform: translateY(-1px);
  box-shadow: 0 7px 18px rgba(37, 99, 235, 0.22);
}

.check-sale-btn:disabled {
  opacity: 0.65;
  cursor: not-allowed;
  transform: none;
}

.stats-grid {
  max-width: 1250px;
  margin: 0 auto 30px;
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 18px;
}

.stat-card {
  display: flex;
  align-items: center;
  gap: 15px;
  padding: 22px;
  background: white;
  border-radius: 18px;
  border: 1px solid #e8ebf0;
  box-shadow: 0 8px 25px rgba(15, 23, 42, 0.05);
  transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.stat-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 15px 35px rgba(15, 23, 42, 0.09);
}

.stat-icon {
  width: 52px;
  height: 52px;
  flex-shrink: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 14px;
  font-size: 24px;
  background: #f1f5f9;
}

.stat-card p {
  margin: 0 0 4px;
  font-size: 12px;
  color: #6b7280;
  font-weight: 600;
}

.stat-card h2 {
  margin: 0;
  font-size: 21px;
  color: #111827;
}

.stat-card span {
  display: block;
  margin-top: 3px;
  font-size: 11px;
  color: #9ca3af;
}

.content-grid {
  max-width: 1250px;
  margin: 0 auto;
  display: grid;
  grid-template-columns: minmax(0, 2fr) minmax(300px, 1fr);
  gap: 22px;
}

.form-card,
.side-card {
  background: white;
  border: 1px solid #e8ebf0;
  border-radius: 20px;
  box-shadow: 0 8px 30px rgba(15, 23, 42, 0.05);
}

.form-card {
  padding: 28px;
}

.card-header {
  margin-bottom: 25px;
}

.card-header h2 {
  margin: 0;
  font-size: 21px;
  color: #111827;
}

.card-header p {
  margin: 6px 0 0;
  color: #9ca3af;
  font-size: 13px;
}

.form-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 20px;
}

.form-group {
  display: flex;
  flex-direction: column;
}

.form-group.full-width {
  grid-column: 1 / -1;
}

.form-group label {
  margin-bottom: 8px;
  font-size: 13px;
  font-weight: 700;
  color: #374151;
}

.input-wrapper {
  display: flex;
  align-items: center;
  min-height: 50px;
  border: 1.5px solid #e5e7eb;
  border-radius: 12px;
  background: #fafbfc;
  padding: 0 13px;
  transition: border-color 0.2s, box-shadow 0.2s, background 0.2s;
}

.input-wrapper:focus-within {
  background: white;
  border-color: #2563eb;
  box-shadow: 0 0 0 4px rgba(37, 99, 235, 0.09);
}

.input-wrapper > span {
  color: #9ca3af;
  font-size: 13px;
  font-weight: 700;
  margin-right: 8px;
}

.input-wrapper .unit {
  margin-left: 8px;
  margin-right: 0;
}

.input-wrapper input {
  width: 100%;
  border: none;
  outline: none;
  background: transparent;
  font-size: 14px;
  color: #111827;
}

.input-wrapper input::placeholder {
  color: #a1a8b3;
}

.input-wrapper input::-webkit-inner-spin-button,
.input-wrapper input::-webkit-outer-spin-button {
  -webkit-appearance: none;
  margin: 0;
}

.transaction-preview {
  margin-top: 24px;
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  background: #f8fafc;
  border: 1px solid #e5e7eb;
  border-radius: 14px;
  overflow: hidden;
}

.transaction-preview > div {
  padding: 15px;
  border-right: 1px solid #e5e7eb;
}

.transaction-preview > div:last-child {
  border-right: none;
}

.transaction-preview span {
  display: block;
  font-size: 11px;
  color: #9ca3af;
  margin-bottom: 4px;
}

.transaction-preview strong {
  font-size: 14px;
  color: #111827;
}

.preview-pending {
  color: #dc2626 !important;
}

.add-trans {
  width: 100%;
  margin-top: 24px;
  height: 52px;
  border: none;
  border-radius: 12px;
  background: #2563eb;
  color: white;
  font-size: 14px;
  font-weight: 700;
  cursor: pointer;
  transition: 0.2s;
}

.add-trans:hover {
  background: #1d4ed8;
  transform: translateY(-2px);
  box-shadow: 0 8px 20px rgba(37, 99, 235, 0.25);
}

.add-trans:disabled {
  opacity: 0.65;
  cursor: not-allowed;
  transform: none;
}

.error-msg,
.success-msg {
  margin: 18px 0 0;
  padding: 12px 15px;
  border-radius: 10px;
  font-size: 13px;
  font-weight: 600;
}

.error-msg {
  background: #fef2f2;
  color: #dc2626;
  border: 1px solid #fecaca;
}

.success-msg {
  background: #f0fdf4;
  color: #16a34a;
  border: 1px solid #bbf7d0;
}

.side-card {
  padding: 28px;
}

.side-icon {
  width: 55px;
  height: 55px;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 15px;
  background: #eff6ff;
  font-size: 25px;
  margin-bottom: 18px;
}

.side-card h2 {
  margin: 0;
  font-size: 20px;
  color: #111827;
}

.side-description {
  margin: 8px 0 25px;
  color: #6b7280;
  line-height: 1.6;
  font-size: 13px;
}

.overview-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 15px 0;
  border-bottom: 1px solid #f0f1f3;
}

.overview-item > div {
  display: flex;
  align-items: center;
  gap: 9px;
  font-size: 13px;
  color: #6b7280;
}

.overview-icon {
  font-size: 17px;
}

.overview-item strong {
  font-size: 13px;
  color: #111827;
}

.overview-item .outstanding {
  color: #dc2626;
}

.refresh-btn {
  width: 100%;
  margin-top: 25px;
  height: 45px;
  border-radius: 10px;
  border: 1px solid #e5e7eb;
  background: #f9fafb;
  color: #374151;
  font-weight: 600;
  cursor: pointer;
  transition: 0.2s;
}

.refresh-btn:hover {
  background: #f3f4f6;
}

@media (max-width: 1000px) {
  .stats-grid {
    grid-template-columns: repeat(2, 1fr);
  }
  .content-grid {
    grid-template-columns: 1fr;
  }
  .search-card form {
    grid-template-columns: 1fr 1fr;
  }
  .check-sale-btn {
    grid-column: 1 / -1;
  }
}

@media (max-width: 650px) {
  .page {
    padding: 18px;
  }
  .header {
    align-items: flex-start;
    flex-direction: column;
  }
  .header h1 {
    font-size: 27px;
  }
  .date-box {
    width: 100%;
  }
  .stats-grid {
    grid-template-columns: 1fr;
  }
  .search-card {
    padding: 18px;
  }
  .search-card form {
    grid-template-columns: 1fr;
  }
  .check-sale-btn {
    grid-column: auto;
  }
  .form-card,
  .side-card {
    padding: 20px;
  }
  .form-grid {
    grid-template-columns: 1fr;
  }
  .form-group.full-width {
    grid-column: auto;
  }
  .transaction-preview {
    grid-template-columns: repeat(2, 1fr);
  }
  .transaction-preview > div:nth-child(2) {
    border-right: none;
  }
  .transaction-preview > div:nth-child(3),
  .transaction-preview > div:nth-child(4) {
    border-top: 1px solid #e5e7eb;
  }
}
</style>
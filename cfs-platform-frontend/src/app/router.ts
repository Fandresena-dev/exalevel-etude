import { createRouter, createWebHistory } from "vue-router";
import Signin from "../features/signin/Signin.vue";
import Dashboard from "../features/dashboard/Dashboard.vue";
import License from "../features/license/License.vue";
import Client from "../features/client/Client.vue";
import ClientDetail from "../features/client/ClientDetail.vue";
import Users from "../features/user/User.vue";
import UserDetail from "../features/user/UserDetail.vue";
import BillingManualsCountry from "../features/billing-manual/BillingManualCountry.vue";
import BillingManualMastercardCountries from "../features/billing-manual/BillingManualMastercardCountries.vue";
import BillingManualMastercardCountriesDetail from "../features/billing-manual/BillingManualMastercardCountriesDetail.vue";
import BillingManualVisaCountries from "../features/billing-manual/BillingManualVisaCountries.vue";
import BillingManualVisaCountriesDetail from "../features/billing-manual/BillingManualVisaCountriesDetail.vue";
import BillingManual from "../features/billing-manual/BillingManualDetail.vue";
import BillingInvoiceCountry from "../features/billing-invoice/BillingInvoiceCountry.vue";
import BillingInvoiceMastercardCountries from "../features/billing-invoice/BillingInvoiceMastercardCountries.vue";
import BillingInvoiceVisaCountries from "../features/billing-invoice/BillingInvoiceVisaCountries.vue";
import BillingInvoiceClient from "../features/billing-invoice/BillingInvoiceClient.vue";
import BillingInvoiceCompany from "../features/billing-invoice/BillingInvoiceCompany.vue";
import BillingInvoice from "../features/billing-invoice/BillingInvoice.vue";
import BillingInvoiceUpload from "../features/billing-invoice/BillingInvoiceUpload.vue";
import BillingInvoiceCompare from "../features/billing-invoice/BillingInvoiceCompare.vue";
import FeeCostAnalysis from "../features/fee-cost-analysis/FeeCostAnalysis.vue";
import FileManager from "../features/filemanager/FileManager.vue";
import Logging from "../features/logging/Logging.vue";
import PasswdSet from "../features/passwd/PasswdSet.vue";
import PasswdSuperUserSet from "../features/passwd/PasswdSuperUserSet.vue";
import AccountProfile from "../features/user-account/Profile.vue";
import AccountSettings from "../features/user-account/Setting.vue";
import AccountLoggingActivity from "../features/user-account/LoggingActivity.vue";

const routes = [
    { path: "/dashboard", component: Dashboard, meta: { requiresAuth: true } },
    { path: "/", component: Signin },
    { path: "/signin", component: Signin },
    { path: "/license", component: License },
    { path: "/clients", component: Client },
    {
        path: "/client/:id",
        name: "client",
        component: ClientDetail,
        props: true,
    },
    { path: "/users", component: Users },
    { path: "/user", component: UserDetail },

    { path: "/billing-manuals", component: BillingManualsCountry },
    { path: "/billing-manuals/mastercard", component: BillingManualMastercardCountries },
    { path: "/billing-manuals/visa", component: BillingManualVisaCountries },
    { path: "/billing-manuals/mastercard/:country_code", component: BillingManualMastercardCountriesDetail },
    { path: "/billing-manuals/visa/:country_code", component: BillingManualVisaCountriesDetail },
    {path: "/billing-manual/:country_code/:manual_id", component: BillingManual},

    { path: "/billing-invoice", component: BillingInvoiceCountry },
    { path: "/billing-invoices/mastercard", component: BillingInvoiceMastercardCountries },
    { path: "/billing-invoices/visa", component: BillingInvoiceVisaCountries },
    { path: "/billing-invoice/:country_code", component: BillingInvoiceClient },
    { path: "/billing-invoice/:country_code/:client", component: BillingInvoiceCompany },
    { path: "/billing-invoice/:country_code/:client/comparators", component: BillingInvoice },
    { path: "/billing-invoice/:country_code/:client/uploads", component: BillingInvoiceUpload },

    {
        path: "/invoice-comparator/:country_code/:client/:event_id/:invoice_id",
        component: BillingInvoiceCompare,
    },
    { path: "/fees", component: FeeCostAnalysis },
    { path: "/files", component: FileManager },
    { path: "/logs", component: Logging },
    { path: "/passwd", component: PasswdSet },
    { path: "/setup", component: PasswdSuperUserSet },
    { path: "/account/profile", component: AccountProfile },
    { path: "/account/settings", component: AccountSettings },
    { path: "/account/logs", component: AccountLoggingActivity },
];

const router = createRouter({ history: createWebHistory(), routes });

export default router;

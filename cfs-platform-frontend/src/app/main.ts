import { createApp } from "vue";
//import "../assets/styles/style.css";
import App from "../App.vue";
import router from "./router";
import { createPinia, setActivePinia } from "pinia";

const app = createApp(App);
const pinia = createPinia();
app.use(router);
app.use(pinia);
setActivePinia(pinia);
app.mount("#app");

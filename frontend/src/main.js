import './index.css'

import { createApp } from 'vue'
import { createPinia } from 'pinia'
import router from './router'
import App from './App.vue'

import { Button, setConfig, frappeRequest, resourcesPlugin } from 'frappe-ui'

import VueApexCharts from "vue3-apexcharts";

import ElementPlus from 'element-plus'
import 'element-plus/dist/index.css'

const pinia = createPinia()
let app = createApp(App)

setConfig('resourceFetcher', frappeRequest)

app.use(pinia)

app.use(VueApexCharts);

app.use(ElementPlus)

app.use(router)
app.use(resourcesPlugin)

app.component('Button', Button)
app.mount('#app')
<template>
    <div class="bg-white rounded-2xl shadow-sm border border-gray-100 p-6 h-[330px] flex flex-col">
        <!-- Header -->
        <div class="flex items-baseline gap-2 mb-6 text-sm">
            <div class="font-semibold text-slate-800">
                Quick Links
            </div>
        </div>

        <!-- Links -->
        <div class="grid grid-cols-1 gap-4">
            <div v-for="link in links" :key="link.label" @click="navigate(link.route)"
                class="flex items-center gap-3 cursor-pointer">
                <!-- Icon -->
                <div class="w-10 h-10 rounded-full flex items-center justify-center" :class="{
                    'bg-red-100 text-red-600': link.label === 'Healthcare',
                    'bg-purple-100 text-purple-600': link.label === 'Lab Test',
                    'bg-green-100 text-green-600': link.label === 'Pharmacy',
                    'bg-amber-100 text-amber-600': link.label === 'HRMS',
                }">
                    <!-- Healthcare -->
                    <svg v-if="link.label === 'Healthcare'" xmlns="http://www.w3.org/2000/svg" fill="none"
                        viewBox="0 0 24 24" stroke-width="1.5" stroke="currentColor" class="w-6 h-6">
                        <path stroke-linecap="round" stroke-linejoin="round"
                            d="M21 8.25c0-2.485-2.099-4.5-4.688-4.5-1.935 0-3.597 1.126-4.312 2.733-.715-1.607-2.377-2.733-4.313-2.733C5.1 3.75 3 5.765 3 8.25c0 7.22 9 12 9 12s9-4.78 9-12Z" />
                    </svg>

                    <!-- Lab Test -->
                    <svg v-else-if="link.label === 'Lab Test'" xmlns="http://www.w3.org/2000/svg" fill="none"
                        viewBox="0 0 24 24" stroke-width="1.5" stroke="currentColor" class="w-6 h-6">
                        <path stroke-linecap="round" stroke-linejoin="round"
                            d="M9.75 3.104v5.714a2.25 2.25 0 0 1-.659 1.591L5 14.5M9.75 3.104c-.251.023-.501.05-.75.082m.75-.082a24.301 24.301 0 0 1 4.5 0m0 0v5.714c0 .597.237 1.17.659 1.591L19.8 15.3M14.25 3.104c.251.023.501.05.75.082M19.8 15.3l-1.57.393A9.065 9.065 0 0 1 12 15a9.065 9.065 0 0 0-6.23-.693L5 14.5m14.8.8 1.402 1.402c1.232 1.232.65 3.318-1.067 3.611A48.309 48.309 0 0 1 12 21c-2.773 0-5.491-.235-8.135-.687-1.718-.293-2.3-2.379-1.067-3.61L5 14.5" />
                    </svg>

                    <!-- Pharmacy -->
                    <svg v-else-if="link.label === 'Pharmacy'" xmlns="http://www.w3.org/2000/svg" fill="none"
                        viewBox="0 0 24 24" stroke-width="1.5" stroke="currentColor" class="w-6 h-6">
                        <path stroke-linecap="round" stroke-linejoin="round"
                            d="M12 9v6m3-3H9m12 0a9 9 0 1 1-18 0 9 9 0 0 1 18 0Z" />
                    </svg>

                    <!-- HRMS -->
                    <svg v-else xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" stroke-width="1.5"
                        stroke="currentColor" class="w-6 h-6">
                        <path stroke-linecap="round" stroke-linejoin="round"
                            d="M15 19.128a9.38 9.38 0 0 0 2.625.372 9.337 9.337 0 0 0 4.121-.952 4.125 4.125 0 0 0-7.533-2.493M15 19.128v-.003c0-1.113-.285-2.16-.786-3.07M15 19.128v.106A12.318 12.318 0 0 1 8.624 21c-2.331 0-4.512-.645-6.374-1.766l-.001-.109a6.375 6.375 0 0 1 11.964-3.07M12 6.375a3.375 3.375 0 1 1-6.75 0 3.375 3.375 0 0 1 6.75 0Zm8.25 2.25a2.625 2.625 0 1 1-5.25 0 2.625 2.625 0 0 1 5.25 0Z" />
                    </svg>
                </div>

                <!-- Label -->
                <div>
                    <p class="text-sm font-semibold text-slate-800">
                        {{ link.label }}
                    </p>
                </div>
            </div>
        </div>
    </div>
</template>

<script setup>
const links = [
    {
        label: "Healthcare",
        route: "/desk/healthcare",
    },
    {
        label: "Lab Test",
        route: "/desk/lab-test",
    },
    {
        label: "Pharmacy",
        route: "/desk/selling",
    },
    {
        label: "HRMS",
        route: "/desk/hr-setup",
    },
]

const navigate = (route) => {
    window.location.href = route
}
</script>
<template>
    <div class="p-6">

        <!-- Header -->
        <DashboardHeader />

        <!-- Top Stat Cards -->
        <div class="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-1 gap-6 mt-6">
            <StatCard />
        </div>

        <!-- Middle Section -->
        <div class="grid grid-cols-1 xl:grid-cols-12 gap-6 mt-6">

            <!-- OPD Visits Trend -->
            <div class="xl:col-span-5">
                <AreaChart />
            </div>

            <!-- Department-wise OPD -->
            <div class="xl:col-span-4">
                <DepartmentChart />
            </div>

            <!-- IPD Occupancy -->
            <div class="xl:col-span-3">
                <GaugeChart />
            </div>

        </div>

        <!-- Bottom Section -->
        <div class="grid grid-cols-1 xl:grid-cols-12 gap-6 mt-3">

            <!-- Revenue Category -->
            <div class="xl:col-span-5">
                <RevenuePieChart />
            </div>

            <!-- Top Doctors -->
            <div class="xl:col-span-4">
                <DoctorList />
            </div>

            <!-- Quick Links -->
            <div class="xl:col-span-3">
                <Quicklinks />
            </div>

        </div>

        <!-- Bottom KPI Cards -->
        <div class="mt-6">
            <BottomMedicalCards />
        </div>

    </div>
</template>

<script setup>
import DashboardHeader from "../components/dashboard/DashboardHeader.vue";
import StatCard from "@/components/dashboard/StatCard.vue";
import DepartmentChart from "@/components/dashboard/DonutChart.vue";
import GaugeChart from "@/components/dashboard/GaugeChart.vue";
import AreaChart from "@/components/dashboard/AreaChart.vue";
import RevenuePieChart from "../components/dashboard/RevenuePieChart.vue";
import DoctorList from "@/components/dashboard/DoctorList.vue";
import BottomMedicalCards from "@/components/dashboard/BottomMedicalCards.vue";
import Quicklinks from "@/components/dashboard/Quicklinks.vue";
</script>
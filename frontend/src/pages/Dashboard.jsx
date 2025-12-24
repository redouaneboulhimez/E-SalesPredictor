import React, { useEffect, useState } from 'react'
import {
  Grid,
  Paper,
  Typography,
  Box,
  CircularProgress,
} from '@mui/material'
import {
  TrendingUp,
  ShoppingCart,
  AttachMoney,
  Assessment,
} from '@mui/icons-material'
import axios from 'axios'
import { Line } from 'react-chartjs-2'
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend,
} from 'chart.js'

ChartJS.register(
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend
)

const StatCard = ({ title, value, icon, color }) => (
  <Paper sx={{ p: 3, height: '100%' }}>
    <Box display="flex" justifyContent="space-between" alignItems="center">
      <Box>
        <Typography color="text.secondary" gutterBottom>
          {title}
        </Typography>
        <Typography variant="h4">{value}</Typography>
      </Box>
      <Box sx={{ color, fontSize: 40 }}>{icon}</Box>
    </Box>
  </Paper>
)

export default function Dashboard() {
  const [stats, setStats] = useState(null)
  const [chartData, setChartData] = useState(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetchDashboardData()
  }, [])

  const fetchDashboardData = async () => {
    try {
      const [statsRes, salesRes] = await Promise.all([
        axios.get('/api/sales/statistics'),
        axios.get('/api/sales?limit=30'),
      ])

      setStats(statsRes.data)

      // Prepare chart data
      const sales = salesRes.data
      if (sales.length > 0) {
        const dates = sales.map((s) => new Date(s.date).toLocaleDateString())
        const revenues = sales.map((s) => s.revenue)

        setChartData({
          labels: dates,
          datasets: [
            {
              label: 'Daily Revenue',
              data: revenues,
              borderColor: 'rgb(75, 192, 192)',
              backgroundColor: 'rgba(75, 192, 192, 0.2)',
              tension: 0.1,
            },
          ],
        })
      }
    } catch (error) {
      console.error('Error fetching dashboard data:', error)
    } finally {
      setLoading(false)
    }
  }

  if (loading) {
    return (
      <Box display="flex" justifyContent="center" alignItems="center" minHeight="400px">
        <CircularProgress />
      </Box>
    )
  }

  return (
    <Box>
      <Typography variant="h4" gutterBottom>
        Dashboard
      </Typography>

      <Grid container spacing={3} sx={{ mt: 2 }}>
        <Grid item xs={12} sm={6} md={3}>
          <StatCard
            title="Total Revenue"
            value={`$${stats?.total_revenue?.toLocaleString() || '0'}`}
            icon={<AttachMoney />}
            color="primary.main"
          />
        </Grid>
        <Grid item xs={12} sm={6} md={3}>
          <StatCard
            title="Total Quantity"
            value={stats?.total_quantity?.toLocaleString() || '0'}
            icon={<ShoppingCart />}
            color="secondary.main"
          />
        </Grid>
        <Grid item xs={12} sm={6} md={3}>
          <StatCard
            title="Transactions"
            value={stats?.total_transactions?.toLocaleString() || '0'}
            icon={<Assessment />}
            color="success.main"
          />
        </Grid>
        <Grid item xs={12} sm={6} md={3}>
          <StatCard
            title="Avg Price"
            value={`$${stats?.average_price?.toFixed(2) || '0'}`}
            icon={<TrendingUp />}
            color="warning.main"
          />
        </Grid>

        <Grid item xs={12}>
          <Paper sx={{ p: 3 }}>
            <Typography variant="h6" gutterBottom>
              Revenue Trend (Last 30 Days)
            </Typography>
            {chartData ? (
              <Line data={chartData} options={{ responsive: true }} />
            ) : (
              <Typography>No data available</Typography>
            )}
          </Paper>
        </Grid>
      </Grid>
    </Box>
  )
}


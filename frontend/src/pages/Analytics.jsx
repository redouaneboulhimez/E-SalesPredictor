import React, { useEffect, useState } from 'react'
import {
  Box,
  Paper,
  Typography,
  Grid,
  CircularProgress,
} from '@mui/material'
import axios from 'axios'
import { Bar, Pie } from 'react-chartjs-2'
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  BarElement,
  ArcElement,
  Title,
  Tooltip,
  Legend,
} from 'chart.js'

ChartJS.register(
  CategoryScale,
  LinearScale,
  BarElement,
  ArcElement,
  Title,
  Tooltip,
  Legend
)

export default function Analytics() {
  const [sales, setSales] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetchSalesData()
  }, [])

  const fetchSalesData = async () => {
    try {
      const response = await axios.get('/api/sales?limit=1000')
      setSales(response.data)
    } catch (error) {
      console.error('Error fetching sales data:', error)
    } finally {
      setLoading(false)
    }
  }

  const getCategoryData = () => {
    const categoryMap = {}
    sales.forEach((sale) => {
      categoryMap[sale.category] = (categoryMap[sale.category] || 0) + sale.revenue
    })

    return {
      labels: Object.keys(categoryMap),
      datasets: [
        {
          label: 'Revenue by Category',
          data: Object.values(categoryMap),
          backgroundColor: [
            'rgba(255, 99, 132, 0.6)',
            'rgba(54, 162, 235, 0.6)',
            'rgba(255, 206, 86, 0.6)',
            'rgba(75, 192, 192, 0.6)',
            'rgba(153, 102, 255, 0.6)',
          ],
        },
      ],
    }
  }

  const getMonthlyData = () => {
    const monthlyMap = {}
    sales.forEach((sale) => {
      const date = new Date(sale.date)
      const monthKey = `${date.getFullYear()}-${String(date.getMonth() + 1).padStart(2, '0')}`
      monthlyMap[monthKey] = (monthlyMap[monthKey] || 0) + sale.revenue
    })

    const sortedMonths = Object.keys(monthlyMap).sort()
    return {
      labels: sortedMonths,
      datasets: [
        {
          label: 'Monthly Revenue',
          data: sortedMonths.map((m) => monthlyMap[m]),
          backgroundColor: 'rgba(75, 192, 192, 0.6)',
        },
      ],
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
        Analytics
      </Typography>

      <Grid container spacing={3} sx={{ mt: 2 }}>
        <Grid item xs={12} md={6}>
          <Paper sx={{ p: 3 }}>
            <Typography variant="h6" gutterBottom>
              Revenue by Category
            </Typography>
            {sales.length > 0 ? (
              <Pie data={getCategoryData()} />
            ) : (
              <Typography>No data available</Typography>
            )}
          </Paper>
        </Grid>

        <Grid item xs={12} md={6}>
          <Paper sx={{ p: 3 }}>
            <Typography variant="h6" gutterBottom>
              Monthly Revenue Trend
            </Typography>
            {sales.length > 0 ? (
              <Bar data={getMonthlyData()} />
            ) : (
              <Typography>No data available</Typography>
            )}
          </Paper>
        </Grid>
      </Grid>
    </Box>
  )
}


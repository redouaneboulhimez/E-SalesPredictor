import React, { useState, useEffect } from 'react'
import {
  Box,
  Paper,
  Typography,
  Button,
  FormControl,
  InputLabel,
  Select,
  MenuItem,
  TextField,
  Grid,
  CircularProgress,
  Alert,
} from '@mui/material'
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

export default function Predictions() {
  const [modelType, setModelType] = useState('linear')
  const [forecastDays, setForecastDays] = useState(30)
  const [prediction, setPrediction] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
  const [comparison, setComparison] = useState(null)

  useEffect(() => {
    fetchComparison()
  }, [])

  const fetchComparison = async () => {
    try {
      const response = await axios.get('/api/models/compare')
      setComparison(response.data)
    } catch (error) {
      // Silently fail if not enough data - this is expected
      if (error.response?.status === 400) {
        console.log('Not enough data for comparison yet')
      } else {
        console.error('Error fetching comparison:', error)
      }
      setComparison(null)
    }
  }

  const handlePredict = async () => {
    try {
      setLoading(true)
      setError('')
      const response = await axios.post('/api/predictions', {
        model_type: modelType,
        forecast_days: forecastDays,
      })
      setPrediction(response.data)
    } catch (error) {
      setError(error.response?.data?.detail || 'Error generating prediction')
    } finally {
      setLoading(false)
    }
  }

  const getChartData = () => {
    if (!prediction) return null

    const dates = prediction.predictions.map((p) => new Date(p.date).toLocaleDateString())
    const values = prediction.predictions.map((p) => p.predicted_revenue)

    return {
      labels: dates,
      datasets: [
        {
          label: 'Predicted Revenue',
          data: values,
          borderColor: 'rgb(75, 192, 192)',
          backgroundColor: 'rgba(75, 192, 192, 0.2)',
          tension: 0.1,
        },
      ],
    }
  }

  return (
    <Box>
      <Typography variant="h4" gutterBottom>
        Sales Predictions
      </Typography>

      {error && (
        <Alert severity="error" sx={{ mb: 2 }} onClose={() => setError('')}>
          {error}
        </Alert>
      )}

      <Paper sx={{ p: 3, mb: 3 }}>
        <Grid container spacing={2}>
          <Grid item xs={12} sm={6}>
            <FormControl fullWidth>
              <InputLabel>Model Type</InputLabel>
              <Select
                value={modelType}
                label="Model Type"
                onChange={(e) => setModelType(e.target.value)}
              >
                <MenuItem value="linear">Linear Regression</MenuItem>
                <MenuItem value="random_forest">Random Forest</MenuItem>
                <MenuItem value="xgboost">XGBoost</MenuItem>
                <MenuItem value="arima">ARIMA</MenuItem>
              </Select>
            </FormControl>
          </Grid>
          <Grid item xs={12} sm={6}>
            <TextField
              fullWidth
              type="number"
              label="Forecast Days"
              value={forecastDays}
              onChange={(e) => setForecastDays(parseInt(e.target.value))}
              inputProps={{ min: 1, max: 365 }}
            />
          </Grid>
          <Grid item xs={12}>
            <Button
              variant="contained"
              onClick={handlePredict}
              disabled={loading}
              fullWidth
            >
              {loading ? <CircularProgress size={24} /> : 'Generate Prediction'}
            </Button>
          </Grid>
        </Grid>
      </Paper>

      <Paper sx={{ p: 3, mb: 3 }}>
        <Typography variant="h6" gutterBottom>
          Model Comparison
        </Typography>
        {comparison ? (
          <Grid container spacing={2}>
            {Object.entries(comparison).map(([model, metrics]) => (
              <Grid item xs={12} sm={6} md={3} key={model}>
                <Paper sx={{ p: 2, bgcolor: 'grey.100' }}>
                  <Typography variant="subtitle1" fontWeight="bold">
                    {model.toUpperCase()}
                  </Typography>
                  {metrics.error ? (
                    <Typography color="error" variant="body2">{metrics.error}</Typography>
                  ) : (
                    <>
                      <Typography variant="body2">RMSE: {metrics.rmse?.toFixed(2)}</Typography>
                      <Typography variant="body2">MAE: {metrics.mae?.toFixed(2)}</Typography>
                      {metrics.r2 !== null && metrics.r2 !== undefined && (
                        <Typography variant="body2">R²: {metrics.r2.toFixed(4)}</Typography>
                      )}
                    </>
                  )}
                </Paper>
              </Grid>
            ))}
          </Grid>
        ) : (
          <Typography color="text.secondary">
            Need at least 10 sales records to compare models. Please import more data.
          </Typography>
        )}
      </Paper>

      {prediction && (
        <Paper sx={{ p: 3 }}>
          <Typography variant="h6" gutterBottom>
            Prediction Results ({prediction.model_type.toUpperCase()})
          </Typography>
          {prediction.metrics && (
            <Box sx={{ mb: 2 }}>
              <Typography>RMSE: {prediction.metrics.rmse?.toFixed(2)}</Typography>
              <Typography>MAE: {prediction.metrics.mae?.toFixed(2)}</Typography>
              {prediction.metrics.r2 && (
                <Typography>R²: {prediction.metrics.r2.toFixed(4)}</Typography>
              )}
            </Box>
          )}
          {getChartData() && (
            <Line data={getChartData()} options={{ responsive: true }} />
          )}
        </Paper>
      )}
    </Box>
  )
}


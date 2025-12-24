import React, { useEffect, useState } from 'react'
import {
  Box,
  Paper,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Typography,
  Button,
  TextField,
  Grid,
  CircularProgress,
  Alert,
} from '@mui/material'
import { Upload as UploadIcon } from '@mui/icons-material'
import axios from 'axios'
import DatePicker from 'react-datepicker'
import 'react-datepicker/dist/react-datepicker.css'

export default function SalesData() {
  const [sales, setSales] = useState([])
  const [loading, setLoading] = useState(true)
  const [startDate, setStartDate] = useState(null)
  const [endDate, setEndDate] = useState(null)
  const [category, setCategory] = useState('')
  const [error, setError] = useState('')

  useEffect(() => {
    fetchSalesData()
  }, [startDate, endDate, category])

  const fetchSalesData = async () => {
    try {
      setLoading(true)
      const params = {}
      if (startDate) params.start_date = startDate.toISOString()
      if (endDate) params.end_date = endDate.toISOString()
      if (category) params.category = category

      const response = await axios.get('/api/sales', { params })
      setSales(response.data)
    } catch (error) {
      setError('Error fetching sales data')
      console.error(error)
    } finally {
      setLoading(false)
    }
  }

  const parseCSVLine = (line) => {
    const result = []
    let current = ''
    let inQuotes = false
    
    for (let i = 0; i < line.length; i++) {
      const char = line[i]
      if (char === '"') {
        inQuotes = !inQuotes
      } else if (char === ',' && !inQuotes) {
        result.push(current.trim())
        current = ''
      } else {
        current += char
      }
    }
    result.push(current.trim())
    return result
  }

  const handleFileUpload = async (event) => {
    const file = event.target.files[0]
    if (!file) return

    setError('')
    const reader = new FileReader()
    reader.onload = async (e) => {
      try {
        const text = e.target.result
        const lines = text.split('\n').filter(line => line.trim())
        
        if (lines.length < 2) {
          setError('CSV file must have at least a header and one data row')
          return
        }

        // Parse header
        const headers = parseCSVLine(lines[0].trim().toLowerCase())
        const expectedHeaders = ['date', 'product_id', 'product_name', 'category', 'quantity', 'price']
        
        // Check if headers match
        if (headers.length < expectedHeaders.length) {
          setError(`CSV must have columns: ${expectedHeaders.join(', ')}`)
          return
        }

        let successCount = 0
        let errorCount = 0
        const errors = []

        // Process rows
        for (let i = 1; i < lines.length; i++) {
          if (!lines[i].trim()) continue
          
          try {
            const values = parseCSVLine(lines[i].trim())
            
            if (values.length < 6) {
              errorCount++
              continue
            }

            // Parse date - handle different formats
            let dateValue = values[0].trim()
            // If date is in format YYYY-MM-DD, use it directly
            // Otherwise try to parse it
            if (!dateValue.match(/^\d{4}-\d{2}-\d{2}$/)) {
              const parsedDate = new Date(dateValue)
              if (isNaN(parsedDate.getTime())) {
                errorCount++
                continue
              }
              // Format as YYYY-MM-DD
              const year = parsedDate.getFullYear()
              const month = String(parsedDate.getMonth() + 1).padStart(2, '0')
              const day = String(parsedDate.getDate()).padStart(2, '0')
              dateValue = `${year}-${month}-${day}`
            }

            const salesData = {
              date: `${dateValue}T00:00:00`, // Add time for datetime parsing
              product_id: values[1]?.trim().replace(/^"|"$/g, '') || '',
              product_name: values[2]?.trim().replace(/^"|"$/g, '') || '',
              category: values[3]?.trim().replace(/^"|"$/g, '') || '',
              quantity: parseInt(values[4]?.trim()) || 0,
              price: parseFloat(values[5]?.trim()) || 0,
            }

            // Validate data
            if (!salesData.date || !salesData.product_id || !salesData.product_name || 
                !salesData.category || salesData.quantity <= 0 || salesData.price <= 0) {
              errorCount++
              continue
            }

            await axios.post('/api/sales', salesData)
            successCount++
          } catch (error) {
            errorCount++
            if (error.response?.data?.detail) {
              errors.push(`Row ${i + 1}: ${error.response.data.detail}`)
            }
          }
        }

        if (successCount > 0) {
          fetchSalesData()
          if (errorCount > 0) {
            setError(`Uploaded ${successCount} records. ${errorCount} records failed.`)
          } else {
            setError('')
          }
        } else {
          setError(`Failed to upload any records. ${errorCount} errors. ${errors.slice(0, 3).join('; ')}`)
        }
      } catch (error) {
        setError(`Error uploading file: ${error.message}`)
        console.error(error)
      }
    }
    reader.readAsText(file)
  }

  if (loading && sales.length === 0) {
    return (
      <Box display="flex" justifyContent="center" alignItems="center" minHeight="400px">
        <CircularProgress />
      </Box>
    )
  }

  return (
    <Box>
      <Typography variant="h4" gutterBottom>
        Sales Data
      </Typography>

      {error && (
        <Alert severity="error" sx={{ mb: 2 }} onClose={() => setError('')}>
          {error}
        </Alert>
      )}

      <Paper sx={{ p: 3, mb: 3 }}>
        <Grid container spacing={2} alignItems="center">
          <Grid item xs={12} sm={4}>
            <DatePicker
              selected={startDate}
              onChange={(date) => setStartDate(date)}
              placeholderText="Start Date"
              dateFormat="yyyy-MM-dd"
              customInput={<TextField fullWidth label="Start Date" />}
            />
          </Grid>
          <Grid item xs={12} sm={4}>
            <DatePicker
              selected={endDate}
              onChange={(date) => setEndDate(date)}
              placeholderText="End Date"
              dateFormat="yyyy-MM-dd"
              customInput={<TextField fullWidth label="End Date" />}
            />
          </Grid>
          <Grid item xs={12} sm={4}>
            <TextField
              fullWidth
              label="Category"
              value={category}
              onChange={(e) => setCategory(e.target.value)}
            />
          </Grid>
          <Grid item xs={12}>
            <Button
              variant="contained"
              component="label"
              startIcon={<UploadIcon />}
            >
              Upload CSV
              <input
                type="file"
                hidden
                accept=".csv"
                onChange={handleFileUpload}
              />
            </Button>
          </Grid>
        </Grid>
      </Paper>

      <TableContainer component={Paper}>
        <Table>
          <TableHead>
            <TableRow>
              <TableCell>Date</TableCell>
              <TableCell>Product ID</TableCell>
              <TableCell>Product Name</TableCell>
              <TableCell>Category</TableCell>
              <TableCell align="right">Quantity</TableCell>
              <TableCell align="right">Price</TableCell>
              <TableCell align="right">Revenue</TableCell>
            </TableRow>
          </TableHead>
          <TableBody>
            {sales.map((sale) => (
              <TableRow key={sale.id}>
                <TableCell>{new Date(sale.date).toLocaleDateString()}</TableCell>
                <TableCell>{sale.product_id}</TableCell>
                <TableCell>{sale.product_name}</TableCell>
                <TableCell>{sale.category}</TableCell>
                <TableCell align="right">{sale.quantity}</TableCell>
                <TableCell align="right">${sale.price.toFixed(2)}</TableCell>
                <TableCell align="right">${sale.revenue.toFixed(2)}</TableCell>
              </TableRow>
            ))}
          </TableBody>
        </Table>
      </TableContainer>
    </Box>
  )
}


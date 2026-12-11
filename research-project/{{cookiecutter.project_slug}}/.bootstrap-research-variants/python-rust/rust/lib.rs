use pyo3::prelude::*;

#[pyfunction]
fn sum_squares(py: Python<'_>, values: Vec<f64>) -> f64 {
    py.detach(move || values.into_iter().map(|value| value * value).sum())
}

#[pymodule]
fn _native(module: &Bound<'_, PyModule>) -> PyResult<()> {
    module.add_function(wrap_pyfunction!(sum_squares, module)?)?;
    Ok(())
}

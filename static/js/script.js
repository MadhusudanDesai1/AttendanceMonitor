function updateStatus() {
    fetch('/api/status')
        .then(response => response.json())
        .then(data => {
            // Update Camera Data
            document.getElementById('student-count').textContent = data.student_count;
            
            // Update Excel Schedule Data
            document.getElementById('course-name').textContent = data.course;
            document.getElementById('expected-count').textContent = data.expected_count;
            
            // Update Connection Badge
            const statusBadge = document.getElementById('connection-status');
            statusBadge.textContent = "Live";
            statusBadge.className = "status-badge active";
        })
        .catch(error => {
            console.error('Error fetching status:', error);
            const statusBadge = document.getElementById('connection-status');
            statusBadge.textContent = "Disconnected";
            statusBadge.className = "status-badge error";
        });
}

// Fetch the status immediately on load, then repeat every 2 seconds
updateStatus();
setInterval(updateStatus, 2000);

// Add click event for the Save Button
document.getElementById('save-btn').addEventListener('click', () => {
    fetch('/api/save')
        .then(response => response.json())
        .then(data => {
            alert(data.message); // Pops up a success message!
        })
        .catch(error => {
            console.error('Error saving record:', error);
            alert("Failed to save record. Check the console.");
        });
});

// Handle Add New Class Form Submission
document.getElementById('add-class-form').addEventListener('submit', function(e) {
    e.preventDefault(); // Prevent the page from reloading
    
    // Gather the data from the inputs
    const classData = {
        course: document.getElementById('new-course').value,
        day: document.getElementById('new-day').value,
        start_time: document.getElementById('new-start').value,
        end_time: document.getElementById('new-end').value,
        expected: document.getElementById('new-expected').value
    };

    // Send it to the Flask backend
    fetch('/api/add_class', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify(classData)
    })
    .then(response => response.json())
    .then(data => {
        alert(data.message);
        document.getElementById('add-class-form').reset(); // Clear the form
    })
    .catch(error => {
        console.error('Error:', error);
        alert("Failed to add class.");
    });
});
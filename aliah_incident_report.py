
reports = []  
report_id_counter = 0  

def submit_report():
    global report_id_counter
    
    print("=== SUBMIT NEW REPORT ===")
    
    reporter_name = input("Enter reporter name: ").strip()
    incident_type = input("Enter incident type: ").strip()
    priority = input("Enter priority : ").strip()
    description = input("Enter incident description: ").strip()
    evidence_input = input("Is there evidence attached? (yes/no): ").strip().lower()
    evidence = evidence_input == "yes"

    
    valid_types = ["lost id", "room issue", "lab equipment damage", "bullying"]
    if incident_type not in valid_types:
        report_status = "Rejected"
    elif len(description) < 10:
        report_status = "Needs Revision"
    elif priority == "high" and evidence:
        report_status = "For Review"
    else:
        report_status = "On Progress"
    
    report_id_counter += 1
    
    report = {
        "report_id": report_id_counter,
        "reporter_name": reporter_name,
        "incident_type": incident_type,
        "priority": priority,
        "description": description,
        "evidence": evidence,
        "status": report_status
    }
    
 
    reports.append(report)
    
    print("Report submitted successfully.")
    print(f"Assigned Report ID: {report['report_id']}")
    print(f"Current Status: {report['status']}")
def review_all_reports():
    
    print("=== ALL SUBMITTED REPORTS ===")
    
    if not reports:
        print("No reports submitted yet.")
        return
    for report in reports:
        print(f"Report ID: {report['report_id']}")
        print(f"Reporter Name: {report['reporter_name']}")
        print(f"Incident Type: {report['incident_type']}")
        print(f"Priority: {report['priority']}")
        print(f"Description: {report['description']}")
        print(f"Evidence Attached: {report['evidence']}")
        print(f"Current Status: {report['status']}")
def update_report_status():
    print("=== UPDATE REPORT STATUS ===")
    
    if not reports:
        print("No reports submitted yet.")
        return
    
    for report in reports:
        print(f"Report ID: {report['report_id']}")
        print(f"Reporter Name: {report['reporter_name']}")
        print(f"Incident Type: {report['incident_type']}")
        print(f"Priority: {report['priority']}")
        print(f"Description: {report['description']}")
        print(f"Evidence Attached: {report['evidence']}")
        print(f"Current Status: {report['status']}")
    
    report_id = int(input("Enter Report ID to update: ").strip())
    
  
    report = None
    for r in reports:
        if r["report_id"] == report_id:
            report = r
            break
    
    if report is None:
        print("Report ID not found.")
        return
    
    print(f"Current Status: {report['status']}")
    print("Allowed New Status: On Progress, For Review, Completed, Rejected, Needs Revision")
    new_status = input("Enter new status: ").strip()
    
  
    allowed_statuses = ["On Progress", "For Review", "Completed", "Rejected", "Needs Revision"]
    if new_status in allowed_statuses:
        report["status"] = new_status
        print("Status updated successfully.")
        print(f"New Status: {new_status}")
    else:
        print("Invalid status. Please enter one of the allowed statuses.")

def count_reports_by_status():
    print("=== REPORT STATUS COUNTS ===")
    
    status_counts = {}
    for report in reports:
        status = report["status"]
        if status not in status_counts:
            status_counts[status] = 0
        status_counts[status] += 1
    
    statuses = ["For Review", "Completed", "On Progress", "Rejected", "Needs Revision"]
    for status in statuses:
        count = status_counts.get(status, 0)
        print(f"{status}: {count}")
def main():
    while True:
        print("=== STUDENT INCIDENT REPORT MANAGEMENT SYSTEM ===")
        print("1. Submit a new report")
        print("2. Review all submitted reports")
        print("3. Update report status")
        print("4. Count reports by status")
        print("5. Exit")
        choice = input("Enter your choice: ").strip()
        print()
        
        if choice == "1":
            submit_report()
        elif choice == "2":
            review_all_reports()
        elif choice == "3":
            update_report_status()
        elif choice == "4":
            count_reports_by_status()
        elif choice == "5":
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Please try again.")
        
        print()


if __name__ == "__main__":
    main()

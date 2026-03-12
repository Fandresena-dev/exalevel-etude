from sqlalchemy import Column, Integer, String, Numeric, ForeignKey, BigInteger, DateTime
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class BillingInvoiceLine(Base):
    __tablename__ = 't_billing_invoice_line'

    id = Column(Integer, primary_key=True)
    document_type = Column(String)
    invoice_number = Column(BigInteger)
    currency = Column(String)
    billing_cycle_date = Column(String)
    invoice_ica = Column(Integer)
    activity_ica = Column(Integer)
    billable_ica = Column(Integer)
    collection_method = Column(String)
    service_code = Column(String)
    service_code_desc = Column(String)
    period_start = Column(String)  
    period_end = Column(String)
    original_invoice_number = Column(String)
    event_id = Column(String)
    event_description = Column(String)
    affiliate = Column(String)
    uom = Column(String)
    
    quantity_amount = Column(Numeric(20, 7))
    rate = Column(Numeric(20, 7))
    charge = Column(Numeric(20, 7))
    tax_charge = Column(Numeric(20, 7))
    total_charge = Column(Numeric(20, 7))
    vat_charge = Column(Numeric(20, 7))
    vat_currency = Column(String)
    vat_code = Column(String)
    vat_rate = Column(Numeric(5, 4))
    sbf_text = Column(String)
    country = Column(String)
    file_metadata_id = Column(Integer, ForeignKey("t_file_metadata.id"))

    def __repr__(self):
        return f"<BillingInvoiceLine(id={self.id}, event_id={self.event_id}, charge={self.charge})>"

class CrossVerificationResult(Base):
    __tablename__ = 't_cross_verification_result'

    id = Column(Integer, primary_key=True)
    invoice_line_id = Column(Integer, ForeignKey("t_billing_invoice_line.id"))  
    matched = Column(String, nullable=False)  # "OK" ou "MISMATCH"
    mismatch_reason = Column(String)
    checked_at = Column(DateTime) 

class ReviewQueue(Base):
    __tablename__ = 't_review_queue'

    id = Column(Integer, primary_key=True)
    invoice_line_id = Column(Integer, ForeignKey("t_billing_invoice_line.id"))
    status = Column(String, default="pending") 
    reason = Column(String)
    resolved_by = Column(String)
    created_at = Column(DateTime)
    resolved_at = Column(DateTime, nullable=True)

class FileMetadata(Base):
    __tablename__ = 't_file_metadata'

    id = Column(Integer, primary_key=True)
    filename = Column(String)
    path = Column(String)
    source = Column(String)  
    uploaded_at = Column(DateTime)
    processed = Column(String, default="no")

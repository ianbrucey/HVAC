# Multi-Stage RFP Workflow Executor

## Quick Command Reference

### Stage 1: Intake & Structured Extraction
**Tool:** Augment Code in VS Code
**Prompt:** `workflow_system/prompts/stage1_extraction.md`

**Command for Augment Code:**
```
Please follow the Stage 1 extraction prompt located at workflow_system/prompts/stage1_extraction.md.

Process the RFP documents located in rfp_source_documents/ folder and:
1. Convert PDFs to clean Markdown (if not already done)
2. Create the TIER 1 document structure in converted_documents/
3. Generate the critical Compliance Matrix as the first priority
4. Organize all extracted information according to the Stage 1 specifications

IMPORTANT: Look in rfp_source_documents/ folder for all source documents to process.

Focus on accuracy above all else. This is the foundation for all subsequent stages.
```

**Expected Outputs:**
- `converted_documents/RFP_Main_Document.md`
- `converted_documents/RFP_Technical_Requirements.md`
- `converted_documents/RFP_Addendum_QA.md` (if applicable)
- `converted_documents/Compliance_Matrix.md`

**Human Quality Gate (5 minutes):**
- [ ] Conversion accuracy check
- [ ] Compliance matrix completeness
- [ ] All mandatory requirements captured

**📋 Detailed Instructions:** See `Human_Instructions_by_Stage.md` - Stage 1 section

---

### Stage 2: Strategic Analysis & Simplification
**Tool:** Gemini (or similar powerful LLM)
**Prompt:** `workflow_system/prompts/stage2_analysis.md`

**Command for Gemini:**
```
I need you to perform Stage 2 strategic analysis following the prompt in workflow_system/prompts/stage2_analysis.md.

Use the TIER 1 documents AND company information I'll provide:

TIER 1 Documents:
[Upload converted RFP documents]

Company Information:
[Upload company_info documents]

Create strategic analysis that leverages our MBE/SBE status, team capabilities, and partnership network for competitive advantage while translating technical requirements into business intelligence.

Generate:
- simple_breakdown/simple_ask.md
- simple_breakdown/task_examples.md
- simple_breakdown/financial_expectations.md
```

**Expected Outputs:**
- `simple_breakdown/simple_ask.md`
- `simple_breakdown/task_examples.md`
- `simple_breakdown/financial_expectations.md`

**Human Quality Gate (15 minutes):**
- [ ] Analogy consistency and effectiveness
- [ ] Business translation accuracy
- [ ] Implementation detail sufficiency

**📋 Detailed Instructions:** See `Human_Instructions_by_Stage.md` - Stage 2 section

---

### Stage 3: Compliant Proposal Generation
**Tool:** Augment Code in VS Code
**Prompt:** `workflow_system/prompts/stage3_generation.md`

**Command for Augment Code:**
```
Please follow the Stage 3 generation prompt located at workflow_system/prompts/stage3_generation.md.

Use ALL context from previous stages PLUS company information:
- TIER 1: All documents in converted_documents/
- TIER 2: All documents in simple_breakdown/
- Company Info: All documents in company_info/

Generate the complete TIER 3 proposal documents in proposal_documents/ following the exact RFP structure and requirements while accurately representing our company capabilities, certifications, and competitive advantages.

CRITICAL: Update the Compliance Matrix with specific response locations for every requirement.
```

**Expected Outputs:**
- Complete proposal document set in `proposal_documents/`
- Updated `proposal_documents/Compliance_Matrix.md`

**Human Quality Gate (10 minutes):**
- [ ] RFP structure compliance
- [ ] Compliance matrix updated
- [ ] All mandatory requirements addressed

**📋 Detailed Instructions:** See `Human_Instructions_by_Stage.md` - Stage 3 section

---

### Stage 4: Final Review & Polish
**Tool:** Human expertise
**Guide:** `workflow_system/prompts/stage4_review.md`

**Process:**
1. **Open the Stage 4 review guide** for your checklist
2. **Conduct compliance audit** using the updated Compliance Matrix
3. **Verify all claims and commitments** for accuracy
4. **Review for professional quality** and competitive positioning
5. **Final optimization** and polish

**Critical Checkpoints:**
- [ ] 100% compliance matrix verification
- [ ] All claims are verifiable
- [ ] Pricing format matches RFP exactly
- [ ] Professional presentation throughout
- [ ] Ready for submission

**📋 Detailed Instructions:** See `Human_Instructions_by_Stage.md` - Stage 4 section
**📋 Quick Reference:** See `Daily_Workflow_Card.md` for printable checklist

---

## Workflow Execution Checklist

### Pre-Execution Setup
- [ ] RFP documents available in workspace
- [ ] Directory structure in place
- [ ] Access to required tools (VS Code + Augment, Gemini)
- [ ] Stage prompts reviewed and understood

### Stage 1 Execution
- [ ] PDF conversion completed (if needed)
- [ ] Stage 1 prompt executed with Augment Code
- [ ] TIER 1 documents generated
- [ ] Compliance Matrix created and verified
- [ ] Human quality gate passed

### Stage 2 Execution  
- [ ] TIER 1 documents provided to Gemini
- [ ] Stage 2 prompt executed
- [ ] TIER 2 strategic analysis generated
- [ ] Analogy consistency verified
- [ ] Human quality gate passed

### Stage 3 Execution
- [ ] All context (TIER 1 + TIER 2) provided to Augment Code
- [ ] Stage 3 prompt executed
- [ ] TIER 3 proposal documents generated
- [ ] Compliance Matrix updated with response locations
- [ ] Human quality gate passed

### Stage 4 Execution
- [ ] Stage 4 review guide followed
- [ ] Compliance audit completed
- [ ] All quality checks passed
- [ ] Final optimization completed
- [ ] Submission readiness confirmed

## Troubleshooting Quick Reference

### Stage 1 Issues
**Problem:** Incomplete Compliance Matrix
**Solution:** Manually scan for "must," "shall," "will" requirements

**Problem:** Poor PDF conversion
**Solution:** Try different conversion tool or manual cleanup

### Stage 2 Issues
**Problem:** Weak strategic analysis
**Solution:** Provide more specific context, refine prompts

**Problem:** Inconsistent analogies
**Solution:** Human refinement and consistency check

### Stage 3 Issues
**Problem:** Wrong proposal structure
**Solution:** Verify exact RFP requirements, recreate structure

**Problem:** Missing compliance responses
**Solution:** Check Compliance Matrix, ensure all items addressed

### Stage 4 Issues
**Problem:** Compliance gaps found
**Solution:** Return to Stage 3, fix issues, update matrix

**Problem:** Quality concerns
**Solution:** Take time for thorough review, don't rush

## Success Metrics

### Process Efficiency
- [ ] Faster overall completion time
- [ ] Fewer errors and revisions needed
- [ ] Better quality outputs at each stage
- [ ] Easier debugging and improvement

### Proposal Quality
- [ ] 100% RFP compliance achieved
- [ ] Professional presentation throughout
- [ ] Strong competitive positioning
- [ ] Accurate and verifiable content

### System Benefits
- [ ] Reusable prompts and processes
- [ ] Scalable to multiple RFPs
- [ ] Continuous improvement capability
- [ ] Team collaboration ready

## Next Steps After First Execution

1. **Document lessons learned** and process improvements
2. **Refine stage prompts** based on experience
3. **Create templates** for common RFP types
4. **Build automation** for repetitive tasks
5. **Scale to multiple concurrent RFPs**

## Emergency Procedures

### If Stage Fails Completely
1. **Don't panic** - your original master prompt is preserved
2. **Identify the specific issue** - which stage and what went wrong
3. **Fall back to previous stage** if needed
4. **Use original master prompt** as emergency backup
5. **Document the issue** for future improvement

### If Time is Critical
1. **Use hybrid approach** - combine new system with original
2. **Focus on compliance** - use Stage 1 Compliance Matrix at minimum
3. **Prioritize quality gates** - don't skip human review steps
4. **Learn for next time** - document what worked under pressure

This executor guide provides the practical commands and checklists needed to implement your new multi-stage workflow system effectively.

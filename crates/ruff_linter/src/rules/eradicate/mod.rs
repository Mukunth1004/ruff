//! Rules from [eradicate](https://pypi.org/project/eradicate/).
pub(crate) mod detection;
pub(crate) mod rules;

#[cfg(test)]
mod tests {
    use std::path::Path;

    use anyhow::Result;

    use crate::registry::Rule;
    use crate::settings::LinterSettings;
    use crate::test::test_path;

    #[test]
    fn tab_indented_comment() -> Result<()> {
        let diagnostics = test_path(
            Path::new("eradicate/ERA001.py"),
            &LinterSettings::for_rule(Rule::CommentedOutCode),
        )?;
        assert!(diagnostics.is_empty());
        Ok(())
    }
}
